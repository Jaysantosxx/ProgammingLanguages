"""
Gerador de Código x86 (AT&T syntax / Linux 32-bit)
Percorre a AST e emite instruções assembler x86.

Convenções adotadas:
  - Variáveis ficam na seção .data como inteiros de 32 bits (dd).
  - Expressões são avaliadas usando EAX como registrador de resultado.
  - EBX é usado como registrador temporário em operações binárias.
  - Labels de controle de fluxo: while_start_N / while_end_N.
"""

from typing import Dict, List
from .ast_nodes import (
    Program, VarDecl, Assignment, WhileStmt,
    Condition, BinOp, NumberLiteral, VarRef,
    Stmt, Expr,
)


class CodegenError(Exception):
    pass


class X86Generator:
    def __init__(self):
        self._vars: Dict[str, int] = {}       
        self._label_counter = 0
        self._data_lines: List[str] = []
        self._text_lines: List[str] = []


    def _new_label(self, prefix: str) -> str:
        self._label_counter += 1
        return f"{prefix}_{self._label_counter}"

    def _emit(self, line: str):
        self._text_lines.append(line)

    def _declare_var(self, name: str, init: int = 0):
        if name in self._vars:
            raise CodegenError(f"Variável '{name}' já declarada.")
        self._vars[name] = init
        self._data_lines.append(f"    {name}:  dd {init}    ; int {name} = {init}")

    def _check_var(self, name: str):
        if name not in self._vars:
            raise CodegenError(f"Variável '{name}' não declarada.")

    def generate(self, program: Program) -> str:
        self._data_lines = [
            "; ============================================================",
            ";  Mini-Linguagem → x86 Assembly (NASM, 32-bit, Linux)",
            ";  Gerado automaticamente pelo Mini Compiler",
            "; ============================================================",
            "",
            "section .data",
        ]
        self._text_lines = [
            "",
            "section .text",
            "    global _start",
            "",
            "_start:",
        ]

        for stmt in program.stmts:
            if isinstance(stmt, VarDecl):
                # avalia literais simples para o dd
                init_val = self._static_eval(stmt.value)
                self._declare_var(stmt.name, init_val)

        for stmt in program.stmts:
            self._gen_stmt(stmt)

        self._emit("")
        self._emit("    ; --- exit(0) ---")
        self._emit("    mov eax, 1         ; syscall: sys_exit")
        self._emit("    xor ebx, ebx       ; código de saída 0")
        self._emit("    int 0x80")

        return "\n".join(self._data_lines + self._text_lines) + "\n"

    def _static_eval(self, expr: Expr) -> int:
        """Tenta avaliar expr em tempo de compilação (sem variáveis)."""
        if isinstance(expr, NumberLiteral):
            return expr.value
        if isinstance(expr, VarRef):
            # Só conseguimos se a variável já foi avaliada estaticamente
            if expr.name in self._vars:
                return self._vars[expr.name]
            return 0   # será corrigido em runtime
        if isinstance(expr, BinOp):
            l = self._static_eval(expr.left)
            r = self._static_eval(expr.right)
            if expr.op == '+': return l + r
            if expr.op == '-': return l - r
            if expr.op == '*': return l * r
        return 0

    def _gen_stmt(self, stmt: Stmt):
        if isinstance(stmt, VarDecl):
            self._gen_var_decl(stmt)
        elif isinstance(stmt, Assignment):
            self._gen_assignment(stmt)
        elif isinstance(stmt, WhileStmt):
            self._gen_while(stmt)
        else:
            raise CodegenError(f"Instrução desconhecida: {type(stmt)}")

    def _gen_var_decl(self, stmt: VarDecl):
        self._emit(f"")
        self._emit(f"    ; --- var {stmt.name} = <expr> ---")
        self._gen_expr(stmt.expr_for_codegen() if hasattr(stmt, 'expr_for_codegen') else stmt.value)
        self._emit(f"    mov [{stmt.name}], eax   ; armazena resultado em {stmt.name}")

    def _gen_assignment(self, stmt: Assignment):
        self._check_var(stmt.name)
        self._emit(f"")
        self._emit(f"    ; --- {stmt.name} = <expr> ---")
        self._gen_expr(stmt.value)
        self._emit(f"    mov [{stmt.name}], eax   ; {stmt.name} ← eax")

    def _gen_while(self, stmt: WhileStmt):
        lbl_start = self._new_label("while_start")
        lbl_end   = self._new_label("while_end")

        self._emit(f"")
        self._emit(f"    ; === while ({self._cond_str(stmt.condition)}) ===")
        self._emit(f"{lbl_start}:")

        self._gen_condition(stmt.condition, lbl_end)

        for s in stmt.body:
            self._gen_stmt(s)

        self._emit(f"    jmp {lbl_start}      ; volta ao topo do while")
        self._emit(f"{lbl_end}:               ; fim do while")

    _JUMP_INVERSE = {
        '>':  'jle',  
        '<':  'jge',
        '>=': 'jl',
        '<=': 'jg',
        '==': 'jne',
        '!=': 'je',
    }

    def _gen_condition(self, cond: Condition, label_false: str):
        """Emite CMP + Jxx que salta para label_false quando a condição for FALSA."""
        self._emit(f"    ; cond: {self._cond_str(cond)}")
        # Avalia lado esquerdo → eax
        self._gen_expr(cond.left)
        self._emit(f"    mov ebx, eax        ; ebx = left")
        # Avalia lado direito → eax
        self._gen_expr(cond.right)
        self._emit(f"    cmp ebx, eax        ; compara left com right")
        jmp = self._JUMP_INVERSE[cond.op]
        self._emit(f"    {jmp} {label_false}  ; sai se condição falsa")

    def _cond_str(self, cond: Condition) -> str:
        return f"{self._expr_str(cond.left)} {cond.op} {self._expr_str(cond.right)}"

    def _gen_expr(self, expr: Expr):
        """Emite código que deixa o resultado da expressão em EAX."""
        if isinstance(expr, NumberLiteral):
            self._emit(f"    mov eax, {expr.value}")

        elif isinstance(expr, VarRef):
            self._check_var(expr.name)
            self._emit(f"    mov eax, [{expr.name}]")

        elif isinstance(expr, BinOp):
            self._gen_expr(expr.right)
            self._emit(f"    push eax            ; empilha right")
            self._gen_expr(expr.left)
            self._emit(f"    pop ebx             ; desempilha right → ebx")

            if expr.op == '+':
                self._emit(f"    add eax, ebx        ; eax = left + right")
            elif expr.op == '-':
                self._emit(f"    sub eax, ebx        ; eax = left - right")
            elif expr.op == '*':
                self._emit(f"    imul eax, ebx       ; eax = left * right")
            else:
                raise CodegenError(f"Operador desconhecido: {expr.op}")

    def _expr_str(self, expr: Expr) -> str:
        if isinstance(expr, NumberLiteral): return str(expr.value)
        if isinstance(expr, VarRef):        return expr.name
        if isinstance(expr, BinOp):
            return f"({self._expr_str(expr.left)} {expr.op} {self._expr_str(expr.right)})"
        return "?"