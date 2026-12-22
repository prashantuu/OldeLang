"""Shared test helpers. Lets every owner test WITHOUT waiting for a teammate's module."""
from __future__ import annotations

from olde.core.tokens import Token, TokenType


def tok(type_: TokenType, lexeme: str = "", literal=None, line: int = 1) -> Token:
    return Token(type_, lexeme, literal, line)


def num(value: float, line: int = 1) -> Token:
    return Token(TokenType.NUMBER, str(value), float(value), line)


def string(text: str, line: int = 1) -> Token:
    return Token(TokenType.STRING, f'"{text}"', text, line)


def ident(name: str, line: int = 1) -> Token:
    return Token(TokenType.IDENTIFIER, name, None, line)


def tokens(*items) -> list[Token]:
    """Build a token list by hand (Parser tests). EOF is appended automatically.

    tokens(num(1), tok(TokenType.PLUS, "+"), num(2), tok(TokenType.SEMICOLON, ";"))
    """
    out = list(items)
    line = out[-1].line if out else 1
    out.append(Token(TokenType.EOF, "", None, line))
    return out


class FakeInterpreter:
    """Stands in for the real Interpreter in Runtime tests (OldeFunction.call, built-ins)."""

    def __init__(self) -> None:
        self.executed: list[tuple[list, object]] = []

    def execute_block(self, statements, environment) -> None:
        self.executed.append((statements, environment))
