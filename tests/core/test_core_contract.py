"""Checks that the shared contracts behave as the handbook says. Do not delete."""
import pytest

from olde.core import ast_nodes as ast
from olde.core.ast_printer import AstPrinter
from olde.core.callables import OldeCallable
from olde.core.errors import ErrorCollector, LexError, OldeRuntimeError, ParseError
from olde.core.signals import ReturnSignal
from olde.core.tokens import KEYWORDS, Token, TokenType
from tests.helpers import FakeInterpreter, ident, num, string, tok, tokens


def test_keywords_cover_the_proposal():
    assert set(KEYWORDS) == {
        "behold", "be", "becometh", "proclaim", "hearken", "should", "otherwise",
        "whilst", "ordain", "render", "aye", "nay", "naught", "and", "or", "not", "aside",
    }
    assert all(isinstance(v, TokenType) for v in KEYWORDS.values())


def test_token_is_immutable_and_has_line():
    t = tok(TokenType.PLUS, "+", line=3)
    assert t.line == 3
    with pytest.raises(Exception):
        t.line = 4  # frozen dataclass


def test_tokens_helper_appends_eof():
    ts = tokens(num(1))
    assert ts[-1].type is TokenType.EOF and len(ts) == 2


def test_accept_dispatches_by_snake_case_name():
    class V:
        def visit_expr_stmt(self, n): return "expr_stmt"
        def visit_list_literal(self, n): return "list_literal"
    assert ast.ExprStmt(ast.Literal(1.0)).accept(V()) == "expr_stmt"
    assert ast.ListLiteral(tok(TokenType.LEFT_BRACKET, "["), []).accept(V()) == "list_literal"


def test_missing_visit_method_is_a_clear_error():
    with pytest.raises(NotImplementedError, match="visit_literal"):
        ast.Literal(1.0).accept(object())


def test_nodes_use_identity_equality():
    a, b = ast.Literal(1.0), ast.Literal(1.0)
    assert a != b and len({a, b}) == 2


def test_every_node_has_a_printer_method():
    printer = AstPrinter()
    for name, cls in vars(ast).items():
        if isinstance(cls, type) and issubclass(cls, (ast.Expr, ast.Stmt)) and cls not in (ast.Expr, ast.Stmt):
            snake = "visit_" + "".join("_" + c.lower() if c.isupper() else c for c in name).lstrip("_")
            assert hasattr(printer, snake), f"AstPrinter is missing {snake}"


def test_printer_expression():
    plus = tok(TokenType.PLUS, "+")
    star = tok(TokenType.STAR, "*")
    tree = ast.PrintStmt(ast.Binary(ast.Grouping(ast.Binary(ast.Literal(4.0), plus, ast.Literal(4.0))), star, ast.Literal(3.0)))
    assert AstPrinter().print(tree) == "(proclaim (* (group (+ 4 4)) 3))"


def test_printer_statements():
    x = ident("x")
    prog = [
        ast.VarDecl(x, ast.ListLiteral(tok(TokenType.LEFT_BRACKET, "["), [ast.Literal(1.0), ast.Literal("a")])),
        ast.AssignStmt(ast.Index(ast.Variable(x), tok(TokenType.LEFT_BRACKET, "["), ast.Literal(0.0)),
                       tok(TokenType.BECOMETH, "becometh"), ast.Literal(None)),
        ast.IfStmt(ast.Literal(True), ast.Block([]), ast.Block([ast.InputStmt(x)])),
        ast.FunDecl(ident("f"), [ident("a"), ident("b")], [ast.ReturnStmt(tok(TokenType.RENDER, "render"))]),
        ast.ExprStmt(ast.Call(ast.Variable(ident("f")), tok(TokenType.RIGHT_PAREN, ")"), [ast.Literal(False)])),
        ast.WhileStmt(ast.Variable(x), ast.Block([])),
    ]
    assert AstPrinter().print(prog).splitlines() == [
        '(behold x (list 1 "a"))',
        "(becometh (index x 0) naught)",
        "(should aye (block) (block (hearken x)))",
        "(ordain f (a b) (render))",
        "(expr (call f nay))",
        "(whilst x (block))",
    ]


def test_error_voice_matches_the_proposal_examples():
    assert OldeRuntimeError("Thou hast spoken of 'count', which hath not been declared", 4).report() == \
        "Alas! Thou hast spoken of 'count', which hath not been declared (line 4)."
    assert ParseError("A ';' was expected after the expression", 7).report() == \
        "Forsooth! A ';' was expected after the expression (line 7)."
    assert LexError("Unexpected character '@'", 2).report().startswith("Hark! ")


def test_error_collector_flags():
    c = ErrorCollector()
    assert not c.had_syntax_error and not c.had_runtime_error
    c.report(ParseError("x", 1))
    assert c.had_syntax_error and not c.had_runtime_error
    c.report(OldeRuntimeError("y", 2))
    assert c.had_runtime_error
    c.clear()
    assert c.errors == []


def test_callable_is_abstract_and_return_signal_carries_value():
    with pytest.raises(TypeError):
        OldeCallable()
    assert ReturnSignal(3.0).value == 3.0 and ReturnSignal().value is None


def test_fake_interpreter_records_blocks():
    f = FakeInterpreter()
    f.execute_block([1], "env")
    assert f.executed == [([1], "env")]
