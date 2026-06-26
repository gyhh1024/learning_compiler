"""Tests for Labs 2-4: Parser.

Lab 2 tests: TestPrimaryExpressions, TestArithmetic, TestComparison,
             TestLogical, TestUnary, TestFunctionCalls
Lab 3 tests: TestStatements
Lab 4 tests: (in test_parser_full.py)

Run: pytest tests/test_parser.py -v
"""

import pytest
from lexer import Lexer
from parser import Parser
from ast_nodes import *


def parse_expr(source: str) -> Expr:
    """Helper: lex and parse a single expression (for Lab 2 tests)."""
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    return parser.parse_expression()


def parse_stmt(source: str) -> Stmt:
    """Helper: lex and parse a single statement (for Lab 3 tests)."""
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    return parser.parse_statement()


# ============================================================
#  Lab 2: Expression Parsing Tests
# ============================================================

class TestPrimaryExpressions:
    def test_integer_literal(self):
        expr = parse_expr("42")
        assert isinstance(expr, IntegerLiteral)
        assert expr.value == 42

    def test_bool_literal_true(self):
        expr = parse_expr("true")
        assert isinstance(expr, BoolLiteral)
        assert expr.value is True

    def test_bool_literal_false(self):
        expr = parse_expr("false")
        assert isinstance(expr, BoolLiteral)
        assert expr.value is False

    def test_variable_reference(self):
        expr = parse_expr("myVar")
        assert isinstance(expr, VarRef)
        assert expr.name == "myVar"

    def test_parenthesized_expr(self):
        expr = parse_expr("(42)")
        assert isinstance(expr, IntegerLiteral)
        assert expr.value == 42


class TestArithmetic:
    def test_simple_addition(self):
        expr = parse_expr("1 + 2")
        assert isinstance(expr, BinaryExpr)
        assert expr.op == "+"
        assert isinstance(expr.left, IntegerLiteral)
        assert expr.left.value == 1
        assert isinstance(expr.right, IntegerLiteral)
        assert expr.right.value == 2

    def test_multiplication_precedence(self):
        """1 + 2 * 3 should parse as 1 + (2 * 3), not (1 + 2) * 3"""
        expr = parse_expr("1 + 2 * 3")
        assert isinstance(expr, BinaryExpr)
        assert expr.op == "+"
        assert isinstance(expr.right, BinaryExpr)
        assert expr.right.op == "*"

    def test_left_associativity(self):
        """1 - 2 - 3 should parse as (1 - 2) - 3"""
        expr = parse_expr("1 - 2 - 3")
        assert isinstance(expr, BinaryExpr)
        assert expr.op == "-"
        assert isinstance(expr.left, BinaryExpr)
        assert expr.left.op == "-"

    def test_subtraction(self):
        expr = parse_expr("5 - 3")
        assert expr.op == "-"

    def test_multiplication(self):
        expr = parse_expr("6 * 7")
        assert expr.op == "*"

    def test_division(self):
        expr = parse_expr("8 / 4")
        assert expr.op == "/"

    def test_modulo(self):
        expr = parse_expr("10 % 3")
        assert expr.op == "%"


class TestComparison:
    def test_equality(self):
        expr = parse_expr("a == b")
        assert expr.op == "=="

    def test_not_equal(self):
        expr = parse_expr("a != b")
        assert expr.op == "!="

    def test_less_than(self):
        expr = parse_expr("x < 10")
        assert expr.op == "<"

    def test_greater_than(self):
        expr = parse_expr("x > 0")
        assert expr.op == ">"

    def test_less_equal(self):
        expr = parse_expr("x <= 5")
        assert expr.op == "<="

    def test_greater_equal(self):
        expr = parse_expr("x >= 1")
        assert expr.op == ">="

    def test_comparison_lower_than_arithmetic(self):
        """a + b == c + d should parse as (a + b) == (c + d)"""
        expr = parse_expr("a + b == c + d")
        assert expr.op == "=="
        assert expr.left.op == "+"
        assert expr.right.op == "+"


class TestLogical:
    def test_and(self):
        expr = parse_expr("true && false")
        assert expr.op == "&&"

    def test_or(self):
        expr = parse_expr("x || y")
        assert expr.op == "||"

    def test_logical_precedence(self):
        """a || b && c should parse as a || (b && c)"""
        expr = parse_expr("a || b && c")
        assert expr.op == "||"


class TestUnary:
    def test_negation(self):
        expr = parse_expr("-5")
        assert isinstance(expr, UnaryExpr)
        assert expr.op == "-"
        assert isinstance(expr.operand, IntegerLiteral)
        assert expr.operand.value == 5

    def test_not(self):
        expr = parse_expr("!flag")
        assert isinstance(expr, UnaryExpr)
        assert expr.op == "!"

    def test_double_negation(self):
        expr = parse_expr("--x")
        assert isinstance(expr, UnaryExpr)
        assert expr.op == "-"
        assert isinstance(expr.operand, UnaryExpr)
        assert expr.operand.op == "-"


class TestFunctionCalls:
    def test_no_args(self):
        expr = parse_expr("foo()")
        assert isinstance(expr, FuncCall)
        assert expr.name == "foo"
        assert expr.args == []

    def test_single_arg(self):
        expr = parse_expr("bar(42)")
        assert isinstance(expr, FuncCall)
        assert expr.name == "bar"
        assert len(expr.args) == 1
        assert isinstance(expr.args[0], IntegerLiteral)

    def test_multiple_args(self):
        expr = parse_expr("add(a, b)")
        assert isinstance(expr, FuncCall)
        assert len(expr.args) == 2

    def test_nested_call(self):
        expr = parse_expr("f(g(1))")
        assert isinstance(expr, FuncCall)
        assert expr.name == "f"
        assert isinstance(expr.args[0], FuncCall)
        assert expr.args[0].name == "g"


# ============================================================
#  Lab 3: Statement Parsing Tests
# ============================================================

class TestStatements:
    def test_var_decl(self):
        stmt = parse_stmt("x: int = 42;")
        assert isinstance(stmt, VarDecl)
        assert stmt.name == "x"
        assert stmt.type_name == "int"
        assert isinstance(stmt.init, IntegerLiteral)
        assert stmt.init.value == 42

    def test_var_decl_bool(self):
        stmt = parse_stmt("flag: bool = true;")
        assert isinstance(stmt, VarDecl)
        assert stmt.name == "flag"
        assert stmt.type_name == "bool"

    def test_assign(self):
        stmt = parse_stmt("x = 10;")
        assert isinstance(stmt, Assign)
        assert stmt.name == "x"
        assert isinstance(stmt.value, IntegerLiteral)

    def test_print(self):
        stmt = parse_stmt("print 42;")
        assert isinstance(stmt, PrintStmt)
        assert isinstance(stmt.value, IntegerLiteral)

    def test_return_with_value(self):
        stmt = parse_stmt("return 5;")
        assert isinstance(stmt, ReturnStmt)
        assert isinstance(stmt.value, IntegerLiteral)

    def test_return_void(self):
        stmt = parse_stmt("return;")
        assert isinstance(stmt, ReturnStmt)
        assert stmt.value is None

    def test_if_statement(self):
        stmt = parse_stmt("if (x) { return 1; }")
        assert isinstance(stmt, IfStmt)
        assert isinstance(stmt.cond, VarRef)
        assert len(stmt.then_body.stmts) == 1
        assert stmt.else_body is None

    def test_if_else_statement(self):
        stmt = parse_stmt("if (x) { return 1; } else { return 2; }")
        assert isinstance(stmt, IfStmt)
        assert stmt.else_body is not None
        assert len(stmt.else_body.stmts) == 1

    def test_while_statement(self):
        stmt = parse_stmt("while (n > 0) { n = n - 1; }")
        assert isinstance(stmt, WhileStmt)
        assert isinstance(stmt.cond, BinaryExpr)
        assert len(stmt.body.stmts) == 1

    def test_block(self):
        stmt = parse_stmt("{ x = 1; y = 2; }")
        assert isinstance(stmt, Block)
        assert len(stmt.stmts) == 2

    def test_expr_stmt(self):
        stmt = parse_stmt("foo();")
        assert isinstance(stmt, ExprStmt)
        assert isinstance(stmt.expr, FuncCall)

    def test_empty_block(self):
        stmt = parse_stmt("{}")
        assert isinstance(stmt, Block)
        assert len(stmt.stmts) == 0
