"""
Parser (Analisador Sintático) para a Mini Linguagem
Consome a lista de tokens produzida pelo Lexer e constrói a AST.

Gramática (BNF simplificada):

  program      ::= stmt* EOF
  stmt         ::= var_decl | assignment | while_stmt
  var_decl     ::= 'var' IDENT '=' expr ';'
  assignment   ::= IDENT '=' expr ';'
  while_stmt   ::= 'while' '(' condition ')' '{' stmt* '}'
  condition    ::= expr rel_op expr
  rel_op       ::= '>' | '<' | '>=' | '<=' | '==' | '!='
  expr         ::= term (( '+' | '-' ) term)*
  term         ::= factor (( '*' ) factor)*
  factor       ::= NUMBER | IDENT | '(' expr ')'
"""

from typing import List
from .lexer import Token, TokenType
from .ast_nodes import (
    Program, VarDecl, Assignment, WhileStmt,
    Condition, BinOp, NumberLiteral, VarRef,
    Stmt, Expr,
)


class ParseError(Exception):
    pass


class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0

    def _cur(self) -> Token:
        return self.tokens[self.pos]

    def _peek(self, offset: int = 1) -> Token:
        idx = self.pos + offset
        return self.tokens[idx] if idx < len(self.tokens) else self.tokens[-1]

    def _advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.type != TokenType.EOF:
            self.pos += 1
        return tok

    def _expect(self, ttype: TokenType) -> Token:
        tok = self._cur()
        if tok.type != ttype:
            raise ParseError(
                f"Linha {tok.line}: esperado {ttype.name}, "
                f"encontrado '{tok.value}' ({tok.type.name})"
            )
        return self._advance()

    def _match(self, *types: TokenType) -> bool:
        return self._cur().type in types

    def parse(self) -> Program:
        stmts: List[Stmt] = []
        while not self._match(TokenType.EOF):
            stmts.append(self._stmt())
        return Program(stmts)

    def _stmt(self) -> Stmt:
        if self._match(TokenType.VAR):
            return self._var_decl()
        if self._match(TokenType.WHILE):
            return self._while_stmt()
        if self._match(TokenType.IDENT):
            return self._assignment()
        tok = self._cur()
        raise ParseError(
            f"Linha {tok.line}: instrução inesperada '{tok.value}'"
        )

    def _var_decl(self) -> VarDecl:
        self._expect(TokenType.VAR)
        name = self._expect(TokenType.IDENT).value
        self._expect(TokenType.ASSIGN)
        value = self._expr()
        self._expect(TokenType.SEMI)
        return VarDecl(name, value)

    def _assignment(self) -> Assignment:
        name = self._expect(TokenType.IDENT).value
        self._expect(TokenType.ASSIGN)
        value = self._expr()
        self._expect(TokenType.SEMI)
        return Assignment(name, value)

    def _while_stmt(self) -> WhileStmt:
        self._expect(TokenType.WHILE)
        self._expect(TokenType.LPAREN)
        cond = self._condition()
        self._expect(TokenType.RPAREN)
        self._expect(TokenType.LBRACE)
        body: List[Stmt] = []
        while not self._match(TokenType.RBRACE, TokenType.EOF):
            body.append(self._stmt())
        self._expect(TokenType.RBRACE)
        return WhileStmt(cond, body)

    _REL_OPS = {
        TokenType.GT:  '>',
        TokenType.LT:  '<',
        TokenType.GTE: '>=',
        TokenType.LTE: '<=',
        TokenType.EQ:  '==',
        TokenType.NEQ: '!=',
    }

    def _condition(self) -> Condition:
        left = self._expr()
        tok = self._cur()
        if tok.type not in self._REL_OPS:
            raise ParseError(
                f"Linha {tok.line}: operador relacional esperado, "
                f"encontrado '{tok.value}'"
            )
        op = self._REL_OPS[self._advance().type]
        right = self._expr()
        return Condition(left, op, right)

    def _expr(self) -> Expr:
        node = self._term()
        while self._match(TokenType.PLUS, TokenType.MINUS):
            op = self._advance().value
            right = self._term()
            node = BinOp(node, op, right)
        return node

    def _term(self) -> Expr:
        node = self._factor()
        while self._match(TokenType.STAR):
            op = self._advance().value
            right = self._factor()
            node = BinOp(node, op, right)
        return node

    def _factor(self) -> Expr:
        tok = self._cur()
        if tok.type == TokenType.NUMBER:
            self._advance()
            return NumberLiteral(int(tok.value))
        if tok.type == TokenType.IDENT:
            self._advance()
            return VarRef(tok.value)
        if tok.type == TokenType.LPAREN:
            self._advance()
            node = self._expr()
            self._expect(TokenType.RPAREN)
            return node
        raise ParseError(
            f"Linha {tok.line}: fator inesperado '{tok.value}'"
        )