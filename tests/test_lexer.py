"""Tests for Lab 1: Lexer.

Run: pytest tests/test_lexer.py -v
"""

import pytest
from lexer import Lexer
from tokens import Token, TokenType


def _token_types(tokens):
    """Extract just the token types from a token list."""
    return [t.type for t in tokens]


def _lexemes(tokens):
    """Extract just the lexemes from a token list."""
    return [t.lexeme for t in tokens]


class TestSingleTokens:
    """Test that individual characters produce correct tokens."""

    def test_integer(self):
        lexer = Lexer("42")
        tokens = lexer.tokenize()
        assert _token_types(tokens) == [TokenType.INTEGER, TokenType.EOF]
        assert tokens[0].lexeme == "42"

    def test_identifier(self):
        lexer = Lexer("hello")
        tokens = lexer.tokenize()
        assert _token_types(tokens) == [TokenType.IDENT, TokenType.EOF]
        assert tokens[0].lexeme == "hello"

    def test_keywords(self):
        keywords = {
            "fn": TokenType.FN,
            "int": TokenType.INT_TYPE,
            "bool": TokenType.BOOL_TYPE,
            "if": TokenType.IF,
            "else": TokenType.ELSE,
            "while": TokenType.WHILE,
            "return": TokenType.RETURN,
            "print": TokenType.PRINT,
        }
        for word, tt in keywords.items():
            lexer = Lexer(word)
            tokens = lexer.tokenize()
            assert tokens[0].type == tt, f"Expected {tt} for '{word}'"

    def test_boolean_literals(self):
        lexer = Lexer("true")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.TRUE

        lexer = Lexer("false")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.FALSE

    def test_symbols(self):
        symbols = {
            "+": TokenType.PLUS, "-": TokenType.MINUS,
            "*": TokenType.STAR, "/": TokenType.SLASH,
            "%": TokenType.PERCENT, "=": TokenType.ASSIGN,
            "(": TokenType.LPAREN, ")": TokenType.RPAREN,
            "{": TokenType.LBRACE, "}": TokenType.RBRACE,
            ";": TokenType.SEMICOLON, ":": TokenType.COLON,
            ",": TokenType.COMMA, "!": TokenType.NOT,
        }
        for sym, tt in symbols.items():
            lexer = Lexer(sym)
            tokens = lexer.tokenize()
            assert tokens[0].type == tt, f"Expected {tt} for '{sym}'"

    def test_two_char_symbols(self):
        tests = {
            "==": TokenType.EQ, "!=": TokenType.NE,
            "<=": TokenType.LE, ">=": TokenType.GE,
            "&&": TokenType.AND, "||": TokenType.OR,
            "->": TokenType.ARROW,
        }
        for sym, tt in tests.items():
            lexer = Lexer(sym)
            tokens = lexer.tokenize()
            assert tokens[0].type == tt, f"Expected {tt} for '{sym}'"

    def test_less_and_greater(self):
        lexer = Lexer("<")
        tokens = lexer.tokenize()
        assert _token_types(tokens) == [TokenType.LT, TokenType.EOF]

        lexer = Lexer(">")
        tokens = lexer.tokenize()
        assert _token_types(tokens) == [TokenType.GT, TokenType.EOF]


class TestTokenPositions:
    """Test that line/col tracking is correct."""

    def test_line_numbers(self):
        lexer = Lexer("a\nb\nc")
        tokens = lexer.tokenize()
        lines = [t.line for t in tokens if t.type != TokenType.EOF]
        assert lines == [1, 2, 3]

    def test_column_numbers(self):
        lexer = Lexer("a  b")
        tokens = lexer.tokenize()
        cols = [t.col for t in tokens if t.type != TokenType.EOF]
        assert cols == [1, 4]


class TestTokenStream:
    """Test multi-token sequences."""

    def test_simple_expression(self):
        lexer = Lexer("1 + 2 * 3")
        tokens = lexer.tokenize()
        assert _lexemes(tokens) == ["1", "+", "2", "*", "3", ""]
        assert _token_types(tokens) == [
            TokenType.INTEGER, TokenType.PLUS,
            TokenType.INTEGER, TokenType.STAR,
            TokenType.INTEGER, TokenType.EOF,
        ]

    def test_variable_declaration(self):
        lexer = Lexer("x: int = 5;")
        tokens = lexer.tokenize()
        assert _token_types(tokens) == [
            TokenType.IDENT, TokenType.COLON, TokenType.INT_TYPE,
            TokenType.ASSIGN, TokenType.INTEGER, TokenType.SEMICOLON,
            TokenType.EOF,
        ]

    def test_function_header(self):
        source = "fn add(a: int, b: int) -> int {"
        lexer = Lexer(source)
        tokens = lexer.tokenize()
        expected = [
            TokenType.FN, TokenType.IDENT, TokenType.LPAREN,
            TokenType.IDENT, TokenType.COLON, TokenType.INT_TYPE,
            TokenType.COMMA, TokenType.IDENT, TokenType.COLON,
            TokenType.INT_TYPE, TokenType.RPAREN, TokenType.ARROW,
            TokenType.INT_TYPE, TokenType.LBRACE, TokenType.EOF,
        ]
        assert _token_types(tokens) == expected
