#!/usr/bin/env python3
"""
Mini Compiler — Ponto de entrada da linha de comando

Uso:
    python compile.py <arquivo.mini> [--target x86|hack] [--ast]

Exemplo:
    python compile.py examples/programa.mini --target x86
    python compile.py examples/programa.mini --target hack
    python compile.py examples/programa.mini --target x86 --ast
"""

import sys
import argparse
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.lexer        import Lexer, LexerError
from src.parser       import Parser, ParseError
from src.codegen_x86  import X86Generator, CodegenError
from src.codegen_hack import HackGenerator, HackCodegenError

def print_ast(node, indent: int = 0):
    pad = "  " * indent
    name = type(node).__name__

    from src.ast_nodes import (
        Program, VarDecl, Assignment, WhileStmt,
        Condition, BinOp, NumberLiteral, VarRef,
    )

    if isinstance(node, Program):
        print(f"{pad}Program")
        for s in node.stmts:
            print_ast(s, indent + 1)

    elif isinstance(node, VarDecl):
        print(f"{pad}VarDecl  name={node.name}")
        print_ast(node.value, indent + 2)

    elif isinstance(node, Assignment):
        print(f"{pad}Assignment  name={node.name}")
        print_ast(node.value, indent + 2)

    elif isinstance(node, WhileStmt):
        print(f"{pad}WhileStmt")
        print(f"{pad}  condition:")
        print_ast(node.condition, indent + 2)
        print(f"{pad}  body:")
        for s in node.body:
            print_ast(s, indent + 2)

    elif isinstance(node, Condition):
        print(f"{pad}Condition  op={node.op}")
        print_ast(node.left,  indent + 2)
        print_ast(node.right, indent + 2)

    elif isinstance(node, BinOp):
        print(f"{pad}BinOp  op={node.op}")
        print_ast(node.left,  indent + 2)
        print_ast(node.right, indent + 2)

    elif isinstance(node, NumberLiteral):
        print(f"{pad}Number({node.value})")

    elif isinstance(node, VarRef):
        print(f"{pad}VarRef({node.name})")

    else:
        print(f"{pad}{name}")

def compile_source(source: str, target: str, show_ast: bool = False) -> str:
    # 1. Análise léxica
    tokens = Lexer(source).tokenize()

    # 2. Análise sintática
    ast = Parser(tokens).parse()

    if show_ast:
        print("\n─── AST ────────────────────────────────")
        print_ast(ast)
        print("────────────────────────────────────────\n")

    # 3. Geração de código
    if target == "x86":
        return X86Generator().generate(ast)
    elif target == "hack":
        return HackGenerator().generate(ast)
    else:
        raise ValueError(f"Target desconhecido: '{target}'. Use 'x86' ou 'hack'.")


def main():
    ap = argparse.ArgumentParser(
        description="Mini Compiler — transpila a mini-linguagem para assembler."
    )
    ap.add_argument("source", help="Arquivo de entrada (.mini)")
    ap.add_argument(
        "--target", choices=["x86", "hack"], default="x86",
        help="Plataforma alvo (padrão: x86)"
    )
    ap.add_argument(
        "--ast", action="store_true",
        help="Exibe a Árvore Sintática Abstrata antes do código"
    )
    ap.add_argument(
        "--out", metavar="ARQUIVO",
        help="Arquivo de saída (padrão: imprime na tela)"
    )
    args = ap.parse_args()

    try:
        with open(args.source, "r", encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"Erro: arquivo '{args.source}' não encontrado.", file=sys.stderr)
        sys.exit(1)

    try:
        asm = compile_source(source, args.target, show_ast=args.ast)
    except (LexerError, ParseError, CodegenError, HackCodegenError) as e:
        print(f"Erro de compilação: {e}", file=sys.stderr)
        sys.exit(1)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(asm)
        print(f"✓ Código gerado em '{args.out}'")
    else:
        print(asm)


if __name__ == "__main__":
    main()