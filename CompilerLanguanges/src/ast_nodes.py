"""
Nós da Árvore Sintática Abstrata (AST)
Cada classe representa um construto da mini-linguagem.
"""

from dataclasses import dataclass, field
from typing import List, Union

@dataclass
class NumberLiteral:
    """Um literal inteiro, ex.: 42"""
    value: int


@dataclass
class VarRef:
    """Referência a uma variável, ex.: x"""
    name: str


@dataclass
class BinOp:
    """Operação binária aritmética: left op right"""
    left:  "Expr"
    op:    str        # '+', '-', '*'
    right: "Expr"


@dataclass
class Condition:
    """Condição booleana usada no while: left op right"""
    left:  "Expr"
    op:    str        # '>', '<', '>=', '<=', '==', '!='
    right: "Expr"

Expr = Union[NumberLiteral, VarRef, BinOp]

@dataclass
class VarDecl:
    """Declaração de variável: var nome = expr;"""
    name:  str
    value: Expr


@dataclass
class Assignment:
    """Atribuição: nome = expr;"""
    name:  str
    value: Expr


@dataclass
class WhileStmt:
    """Loop while: while (cond) { corpo }"""
    condition: Condition
    body:      List["Stmt"] = field(default_factory=list)


Stmt = Union[VarDecl, Assignment, WhileStmt]


@dataclass
class Program:
    """Nó raiz: uma sequência de instruções."""
    stmts: List[Stmt] = field(default_factory=list)