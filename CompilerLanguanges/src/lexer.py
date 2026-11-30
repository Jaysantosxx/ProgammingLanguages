"""
Lexer (Analisador Léxico) para a Mini Linguagem
Tokeniza o código-fonte em uma sequência de tokens.
"""

import re
from dataclasses import dataclass
from enum import Enum, auto
from typing import List


class TokenType(Enum):
    VAR    = auto()
    WHILE  = auto()
    IDENT  = auto()
    NUMBER = auto()
    PLUS   = auto()
    MINUS  = auto()
    STAR   = auto()
    GT     = auto()
    LT     = auto()
    GTE    = auto()
    LTE    = auto()
    EQ     = auto()  
    NEQ    = auto()  
    ASSIGN = auto()  
    SEMI   = auto()  
    LBRACE = auto()  
    RBRACE = auto()  
    LPAREN = auto()  
    RPAREN = auto()  
    EOF    = auto()


@dataclass
class Token:
    type: TokenType
    value: str
    line: int

_SIMPLE = {
    '+': TokenType.PLUS,
    '-': TokenType.MINUS,
    '*': TokenType.STAR,
    ';': TokenType.SEMI,
    '{': TokenType.LBRACE,
    '}': TokenType.RBRACE,
    '(': TokenType.LPAREN,
    ')': TokenType.RPAREN,
}

_KEYWORDS = {
    'var':   TokenType.VAR,
    'while': TokenType.WHILE,
}


class LexerError(Exception):
    pass


class Lexer:
    """
    Percorre o código-fonte caractere a caractere e produz tokens.
    """

    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1

    def _cur(self) -> str:
        return self.source[self.pos] if self.pos < len(self.source) else '\0'

    def _peek(self) -> str:
        p = self.pos + 1
        return self.source[p] if p < len(self.source) else '\0'

    def _advance(self) -> str:
        ch = self._cur()
        self.pos += 1
        if ch == '\n':
            self.line += 1
        return ch

    def _skip_whitespace_and_comments(self):
        while self.pos < len(self.source):
            ch = self._cur()
            if ch in ' \t\r\n':
                self._advance()
            elif ch == '/' and self._peek() == '/':
                # comentário de linha
                while self._cur() not in ('\n', '\0'):
                    self._advance()
            else:
                break

    def tokenize(self) -> List[Token]:
        tokens: List[Token] = []
        while True:
            self._skip_whitespace_and_comments()
            if self.pos >= len(self.source):
                tokens.append(Token(TokenType.EOF, '', self.line))
                break

            start_line = self.line
            ch = self._cur()

            if ch.isdigit():
                num = ''
                while self._cur().isdigit():
                    num += self._advance()
                tokens.append(Token(TokenType.NUMBER, num, start_line))
                continue

            if ch.isalpha() or ch == '_':
                ident = ''
                while self._cur().isalnum() or self._cur() == '_':
                    ident += self._advance()
                ttype = _KEYWORDS.get(ident, TokenType.IDENT)
                tokens.append(Token(ttype, ident, start_line))
                continue

            two = ch + self._peek()
            if two == '>=':
                self._advance(); self._advance()
                tokens.append(Token(TokenType.GTE, '>=', start_line))
                continue
            if two == '<=':
                self._advance(); self._advance()
                tokens.append(Token(TokenType.LTE, '<=', start_line))
                continue
            if two == '==':
                self._advance(); self._advance()
                tokens.append(Token(TokenType.EQ, '==', start_line))
                continue
            if two == '!=':
                self._advance(); self._advance()
                tokens.append(Token(TokenType.NEQ, '!=', start_line))
                continue

            if ch == '>':
                self._advance()
                tokens.append(Token(TokenType.GT, '>', start_line))
                continue
            if ch == '<':
                self._advance()
                tokens.append(Token(TokenType.LT, '<', start_line))
                continue
            if ch == '=':
                self._advance()
                tokens.append(Token(TokenType.ASSIGN, '=', start_line))
                continue

            # Símbolos simples
            if ch in _SIMPLE:
                self._advance()
                tokens.append(Token(_SIMPLE[ch], ch, start_line))
                continue

            raise LexerError(f"Linha {self.line}: caractere inesperado '{ch}'")

        return tokens