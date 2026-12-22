"""AST contract: Parser (Module 2) builds these, Interpreter (Module 4) executes them.

SHARED FILE. Changes need approval from all four owners.

* Every node has accept(visitor), which calls visitor.visit_<snake_case_class_name>(node).
  Example: Binary -> visit_binary, ExprStmt -> visit_expr_stmt, VarDecl -> visit_var_decl.
* Nodes use identity equality (eq=False) so the resolver can use them as dict keys.
  To compare trees in tests, compare AstPrinter output (olde/core/ast_printer.py).
* Tokens are stored wherever an error message needs a line number.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Optional

from olde.core.tokens import Token

_SNAKE = re.compile(r"(?<!^)(?=[A-Z])")


class Node:
    def accept(self, visitor):
        name = "visit_" + _SNAKE.sub("_", type(self).__name__).lower()
        method = getattr(visitor, name, None)
        if method is None:
            raise NotImplementedError(f"{type(visitor).__name__} has no method {name}")
        return method(self)


class Expr(Node):
    pass


class Stmt(Node):
    pass


# ---------------------------------------------------------------- expressions
@dataclass(eq=False)
class Literal(Expr):          # 1.0  "text"  aye  nay  naught   (value is the Python value)
    value: Any


@dataclass(eq=False)
class Grouping(Expr):         # ( expression )
    expression: Expr


@dataclass(eq=False)
class Unary(Expr):            # not x   -x
    operator: Token
    right: Expr


@dataclass(eq=False)
class Binary(Expr):           # + - * / %  == !=  < <= > >=
    left: Expr
    operator: Token
    right: Expr


@dataclass(eq=False)
class Logical(Expr):          # and  or   (short-circuit)
    left: Expr
    operator: Token
    right: Expr


@dataclass(eq=False)
class Variable(Expr):         # a name used as a value
    name: Token


@dataclass(eq=False)
class Call(Expr):             # callee ( arguments )   paren = the ")" token, used for error lines
    callee: Expr
    paren: Token
    arguments: list[Expr]


@dataclass(eq=False)
class ListLiteral(Expr):      # [ a, b, c ]   bracket = the "[" token
    bracket: Token
    elements: list[Expr]


@dataclass(eq=False)
class Index(Expr):            # obj [ index ]   bracket = the "[" token
    obj: Expr
    bracket: Token
    index: Expr


# ----------------------------------------------------------------- statements
@dataclass(eq=False)
class ExprStmt(Stmt):         # expression ;
    expression: Expr


@dataclass(eq=False)
class VarDecl(Stmt):          # behold name be initializer ;   (initializer is required)
    name: Token
    initializer: Expr


@dataclass(eq=False)
class AssignStmt(Stmt):       # target becometh value ;   target is Variable or Index
    target: Expr
    equals: Token             # the "becometh" token (error line)
    value: Expr


@dataclass(eq=False)
class PrintStmt(Stmt):        # proclaim expression ;
    expression: Expr


@dataclass(eq=False)
class InputStmt(Stmt):        # hearken name ;
    name: Token


@dataclass(eq=False)
class Block(Stmt):            # { statements }
    statements: list[Stmt]


@dataclass(eq=False)
class IfStmt(Stmt):           # should cond { } [ otherwise { } ]
    condition: Expr
    then_branch: Block
    else_branch: Optional[Block] = None


@dataclass(eq=False)
class WhileStmt(Stmt):        # whilst cond { }
    condition: Expr
    body: Block


@dataclass(eq=False)
class FunDecl(Stmt):          # ordain name ( params ) { body }   body = the block's statements
    name: Token
    params: list[Token]
    body: list[Stmt]


@dataclass(eq=False)
class ReturnStmt(Stmt):       # render [value] ;   keyword = the "render" token
    keyword: Token
    value: Optional[Expr] = None
