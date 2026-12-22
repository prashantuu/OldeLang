"""Token contract: Lexer (Module 1) -> Parser (Module 2).

SHARED FILE. Changes need approval from all four owners.
Only line numbers are tracked (no columns): that is all the error voice needs.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto
from typing import Any


class TokenType(Enum):
    # single-character tokens
    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()
    LEFT_BRACE = auto()
    RIGHT_BRACE = auto()
    LEFT_BRACKET = auto()
    RIGHT_BRACKET = auto()
    COMMA = auto()
    MINUS = auto()
    PLUS = auto()
    SEMICOLON = auto()
    SLASH = auto()
    STAR = auto()
    PERCENT = auto()
    # one- or two-character tokens
    BANG_EQUAL = auto()     # !=
    EQUAL_EQUAL = auto()    # ==
    GREATER = auto()
    GREATER_EQUAL = auto()
    LESS = auto()
    LESS_EQUAL = auto()
    # literals
    IDENTIFIER = auto()
    STRING = auto()         # literal: the text without quotes (str)
    NUMBER = auto()         # literal: float
    # keywords
    BEHOLD = auto()         # declare variable
    BE = auto()             # ... "behold x be 5;"
    BECOMETH = auto()       # assignment statement
    PROCLAIM = auto()       # print
    HEARKEN = auto()        # read input
    SHOULD = auto()         # if
    OTHERWISE = auto()      # else
    WHILST = auto()         # while
    ORDAIN = auto()         # function declaration
    RENDER = auto()         # return
    AYE = auto()            # true
    NAY = auto()            # false
    NAUGHT = auto()         # null
    AND = auto()
    OR = auto()
    NOT = auto()
    ASIDE = auto()          # comment to end of line; the scanner consumes it and never emits it
    EOF = auto()


KEYWORDS: dict[str, TokenType] = {
    "behold": TokenType.BEHOLD,
    "be": TokenType.BE,
    "becometh": TokenType.BECOMETH,
    "proclaim": TokenType.PROCLAIM,
    "hearken": TokenType.HEARKEN,
    "should": TokenType.SHOULD,
    "otherwise": TokenType.OTHERWISE,
    "whilst": TokenType.WHILST,
    "ordain": TokenType.ORDAIN,
    "render": TokenType.RENDER,
    "aye": TokenType.AYE,
    "nay": TokenType.NAY,
    "naught": TokenType.NAUGHT,
    "and": TokenType.AND,
    "or": TokenType.OR,
    "not": TokenType.NOT,
    "aside": TokenType.ASIDE,
}


@dataclass(frozen=True)
class Token:
    type: TokenType
    lexeme: str          # exact source text ("" for EOF)
    literal: Any         # float for NUMBER, str for STRING, otherwise None
    line: int            # 1-based

    def __str__(self) -> str:
        return f"{self.type.name} {self.lexeme!r} {self.literal!r}"
