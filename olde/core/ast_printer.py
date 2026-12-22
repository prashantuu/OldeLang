"""Debug printer: turns an AST into a one-line S-expression so tests can compare trees as text.

Starter version supplied so Parser tests can start on day one. The Parser owner may extend it
(additive changes only: do not change the output of existing nodes without a contract change).

    proclaim (4 + 4) * 3;   ->   (proclaim (* (group (+ 4 4)) 3))
"""
from __future__ import annotations

from olde.core import ast_nodes as ast


class AstPrinter:
    def print(self, node) -> str:
        """Accepts one node or a list of statements (joined by newlines)."""
        if isinstance(node, list):
            return "\n".join(n.accept(self) for n in node)
        return node.accept(self)

    def _join(self, head: str, *parts) -> str:
        return "(" + " ".join([head, *[p if isinstance(p, str) else p.accept(self) for p in parts]]) + ")"

    # expressions
    def visit_literal(self, n):
        v = n.value
        if v is None:
            return "naught"
        if v is True:
            return "aye"
        if v is False:
            return "nay"
        if isinstance(v, float):
            return str(int(v)) if v.is_integer() else repr(v)
        return '"' + str(v) + '"'

    def visit_grouping(self, n):
        return self._join("group", n.expression)

    def visit_unary(self, n):
        return self._join(n.operator.lexeme, n.right)

    def visit_binary(self, n):
        return self._join(n.operator.lexeme, n.left, n.right)

    visit_logical = visit_binary

    def visit_variable(self, n):
        return n.name.lexeme

    def visit_call(self, n):
        return self._join("call", n.callee, *n.arguments)

    def visit_list_literal(self, n):
        return self._join("list", *n.elements)

    def visit_index(self, n):
        return self._join("index", n.obj, n.index)

    # statements
    def visit_expr_stmt(self, n):
        return self._join("expr", n.expression)

    def visit_var_decl(self, n):
        return self._join("behold", n.name.lexeme, n.initializer)

    def visit_assign_stmt(self, n):
        return self._join("becometh", n.target, n.value)

    def visit_print_stmt(self, n):
        return self._join("proclaim", n.expression)

    def visit_input_stmt(self, n):
        return self._join("hearken", n.name.lexeme)

    def visit_block(self, n):
        return self._join("block", *n.statements)

    def visit_if_stmt(self, n):
        parts = [n.condition, n.then_branch] + ([n.else_branch] if n.else_branch else [])
        return self._join("should", *parts)

    def visit_while_stmt(self, n):
        return self._join("whilst", n.condition, n.body)

    def visit_fun_decl(self, n):
        params = "(" + " ".join(p.lexeme for p in n.params) + ")"
        return self._join("ordain", n.name.lexeme, params, *n.body)

    def visit_return_stmt(self, n):
        return self._join("render", *([n.value] if n.value else []))
