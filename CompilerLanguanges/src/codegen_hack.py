"""
Gerador de Código Hack Assembly (plataforma Nand2Tetris)
Traduz a AST para instruções da linguagem Hack Assembly.

Arquitetura Hack:
  - Registradores especiais: A (endereço/valor), D (dados), M (RAM[A])
  - Instruções A: @valor  →  A = valor
  - Instruções C: dest=comp;jump
  - RAM[0..15]: registradores gerais R0-R15
  - Variáveis: declaradas via @nome (o assembler Hack as aloca automaticamente)
  - Saltos: D;JGT, D;JLT, D;JEQ, D;JNE, D;JGE, D;JLE, 0;JMP

Convenção usada neste gerador:
  - Resultado de expressões vai sempre para D.
  - Para operações binárias, o operando esquerdo é salvo em R13,
    o direito fica em D, depois operamos.
  - Variáveis ficam em RAM (Hack aloca automaticamente por nome).
"""

from typing import Dict, List
from .ast_nodes import (
    Program, VarDecl, Assignment, WhileStmt,
    Condition, BinOp, NumberLiteral, VarRef,
    Stmt, Expr,
)


class HackCodegenError(Exception):
    pass


class HackGenerator:
    def __init__(self):
        self._vars: Dict[str, bool] = {}   # nome → declarado?
        self._label_counter = 0
        self._lines: List[str] = []

    def _new_label(self, prefix: str) -> str:
        self._label_counter += 1
        return f"{prefix.upper()}_{self._label_counter}"

    def _emit(self, line: str):
        self._lines.append(line)

    def _check_var(self, name: str):
        if name not in self._vars:
            raise HackCodegenError(f"Variável '{name}' não declarada.")

    def generate(self, program: Program) -> str:
        self._lines = [
            "// ============================================================",
            "//  Mini-Linguagem → Hack Assembly (Nand2Tetris)",
            "//  Gerado automaticamente pelo Mini Compiler",
            "// ============================================================",
            "",
        ]

        for stmt in program.stmts:
            if isinstance(stmt, VarDecl):
                if stmt.name in self._vars:
                    raise HackCodegenError(f"Variável '{stmt.name}' já declarada.")
                self._vars[stmt.name] = True

        for stmt in program.stmts:
            self._gen_stmt(stmt)

        self._emit("")
        self._emit("// --- fim do programa (loop infinito) ---")
        self._emit("(END)")
        self._emit("@END")
        self._emit("0;JMP")

        return "\n".join(self._lines) + "\n"

    def _gen_stmt(self, stmt: Stmt):
        if isinstance(stmt, VarDecl):
            self._gen_var_decl(stmt)
        elif isinstance(stmt, Assignment):
            self._gen_assignment(stmt)
        elif isinstance(stmt, WhileStmt):
            self._gen_while(stmt)
        else:
            raise HackCodegenError(f"Instrução desconhecida: {type(stmt)}")

    def _gen_var_decl(self, stmt: VarDecl):
        self._emit(f"")
        self._emit(f"// var {stmt.name} = <expr>")
        self._gen_expr(stmt.value)        # resultado → D
        self._emit(f"@{stmt.name}")
        self._emit(f"M=D                  // {stmt.name} = D")

    def _gen_assignment(self, stmt: Assignment):
        self._check_var(stmt.name)
        self._emit(f"")
        self._emit(f"// {stmt.name} = <expr>")
        self._gen_expr(stmt.value)
        self._emit(f"@{stmt.name}")
        self._emit(f"M=D                  // {stmt.name} = D")

    def _gen_while(self, stmt: WhileStmt):
        lbl_start = self._new_label("WHILE_START")
        lbl_end   = self._new_label("WHILE_END")

        self._emit(f"")
        self._emit(f"// === while ({self._cond_str(stmt.condition)}) ===")
        self._emit(f"({lbl_start})")

        self._gen_condition(stmt.condition, lbl_end)

        for s in stmt.body:
            self._gen_stmt(s)

        self._emit(f"@{lbl_start}")
        self._emit(f"0;JMP                // volta ao topo do while")
        self._emit(f"({lbl_end})          // fim do while")

    def _gen_condition(self, cond: Condition, label_false: str):
        """
        Avalia (left op right).
        Estratégia: calcula left - right em D e usa jump condicional.
        """
        self._emit(f"// cond: {self._cond_str(cond)}")

        self._gen_expr(cond.left)
        self._emit("@R13")
        self._emit("M=D                  // R13 = left")

        self._gen_expr(cond.right)

        self._emit("@R13")
        self._emit("D=M-D               // D = left - right")

        jump_map = {
            '>':  'JLE',
            '<':  'JGE',
            '>=': 'JLT',
            '<=': 'JGT',
            '==': 'JNE',
            '!=': 'JEQ',
        }
        jmp = jump_map[cond.op]
        self._emit(f"@{label_false}")
        self._emit(f"D;{jmp}             // sai se condição falsa")

    def _cond_str(self, cond: Condition) -> str:
        return f"{self._expr_str(cond.left)} {cond.op} {self._expr_str(cond.right)}"

    def _gen_expr(self, expr: Expr):
        """Emite código que deixa o resultado em D."""
        if isinstance(expr, NumberLiteral):
            self._emit(f"@{expr.value}")
            self._emit(f"D=A              // D = {expr.value}")

        elif isinstance(expr, VarRef):
            self._check_var(expr.name)
            self._emit(f"@{expr.name}")
            self._emit(f"D=M              // D = {expr.name}")

        elif isinstance(expr, BinOp):
            # Avalia o lado esquerdo → D → R14
            self._gen_expr(expr.left)
            self._emit("@R14")
            self._emit("M=D              // R14 = left")

            self._gen_expr(expr.right)

            self._emit("@R14")
            if expr.op == '+':
                self._emit("D=M+D        // D = left + right")
            elif expr.op == '-':
                self._emit("D=M-D        // D = left - right")
            elif expr.op == '*':
                self._emit("// MULT: R14 * D (usando sub-rotina)")
                self._emit("M=D          // salva right em R14 temporariamente")
                self._emit_mul_inline()
            else:
                raise HackCodegenError(f"Operador desconhecido: {expr.op}")

    def _emit_mul_inline(self):
        """
        Multiplicação por adição repetida em Hack Assembly.
        Assume: R14 = left (multiplicando), D = right (multiplicador)
        Resultado final em D.
        Usa R15 como acumulador e R13 como contador.
        """
        lbl_loop  = self._new_label("MUL_LOOP")
        lbl_done  = self._new_label("MUL_DONE")

        self._emit("// --- início da multiplicação ---")
        self._emit("@R13")
        self._emit("M=D              // R13 = right (contador)")
        self._emit("@R15")
        self._emit("M=0              // R15 = 0 (acumulador)")
        self._emit(f"({lbl_loop})")
        self._emit("@R13")
        self._emit("D=M")
        self._emit(f"@{lbl_done}")
        self._emit("D;JEQ            // se contador == 0, termina")
        self._emit("@R14")
        self._emit("D=M")
        self._emit("@R15")
        self._emit("M=M+D            // acumulador += left")
        self._emit("@R13")
        self._emit("M=M-1            // contador--")
        self._emit(f"@{lbl_loop}")
        self._emit("0;JMP")
        self._emit(f"({lbl_done})")
        self._emit("@R15")
        self._emit("D=M              // D = resultado da multiplicação")
        self._emit("// --- fim da multiplicação ---")

    def _expr_str(self, expr: Expr) -> str:
        if isinstance(expr, NumberLiteral): return str(expr.value)
        if isinstance(expr, VarRef):        return expr.name
        if isinstance(expr, BinOp):
            return f"({self._expr_str(expr.left)} {expr.op} {self._expr_str(expr.right)})"
        return "?"