"""Full parser integration tests (requires Labs 2-4).

Run: pytest tests/test_parser_full.py -v
"""

import pytest
from lexer import Lexer
from parser import Parser
from ast_nodes import *


def parse(source: str) -> Program:
    """Helper: lex and parse a complete MiniLang program."""
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    return parser.parse_program()


class TestFunctionParsing:
    def test_empty_function(self):
        prog = parse("fn main() { }")
        assert len(prog.funcs) == 1
        func = prog.funcs[0]
        assert func.name == "main"
        assert func.params == []
        assert func.body.stmts == []

    def test_function_with_params(self):
        prog = parse("fn add(a: int, b: int) -> int { return a + b; }")
        func = prog.funcs[0]
        assert func.name == "add"
        assert len(func.params) == 2
        assert func.params[0].name == "a"
        assert func.params[0].type_name == "int"
        assert func.params[1].name == "b"
        assert func.params[1].type_name == "int"
        assert func.return_type == "int"
        assert len(func.body.stmts) == 1

    def test_multiple_functions(self):
        prog = parse("""
        fn foo() -> int { return 1; }
        fn bar() -> int { return 2; }
        """)
        assert len(prog.funcs) == 2
        assert prog.funcs[0].name == "foo"
        assert prog.funcs[1].name == "bar"

    def test_function_with_bool_return(self):
        prog = parse("fn isZero(n: int) -> bool { return n == 0; }")
        assert prog.funcs[0].return_type == "bool"

    def test_function_with_no_return_type(self):
        """If no -> type is specified, defaults to 'int'."""
        prog = parse("fn main() { }")
        assert prog.funcs[0].return_type == "int"

    def test_function_no_params(self):
        prog = parse("fn main() { print 1; }")
        assert prog.funcs[0].params == []

    def test_function_single_param(self):
        prog = parse("fn square(x: int) -> int { return x * x; }")
        assert len(prog.funcs[0].params) == 1
        assert prog.funcs[0].params[0].name == "x"


class TestFullPrograms:
    def test_fibonacci_program(self):
        source = """
        fn fib(n: int) -> int {
            if (n < 2) {
                return n;
            }
            return fib(n - 1) + fib(n - 2);
        }

        fn main() {
            print fib(10);
        }
        """
        prog = parse(source)
        assert len(prog.funcs) == 2

        fib = prog.funcs[0]
        assert fib.name == "fib"
        assert len(fib.params) == 1
        assert len(fib.body.stmts) == 2  # if + return

        main_fn = prog.funcs[1]
        assert main_fn.name == "main"
        assert len(main_fn.body.stmts) == 1

    def test_factorial_program(self):
        source = """
        fn factorial(n: int) -> int {
            if (n == 0) {
                return 1;
            }
            return n * factorial(n - 1);
        }

        fn main() {
            print factorial(5);
        }
        """
        prog = parse(source)
        assert len(prog.funcs) == 2

    def test_multi_function_program(self):
        source = """
        fn double(x: int) -> int { return x * 2; }
        fn triple(x: int) -> int { return x * 3; }
        fn main() { print double(triple(5)); }
        """
        prog = parse(source)
        assert len(prog.funcs) == 3

    def test_nested_if(self):
        source = """
        fn main() {
            if (true) {
                if (false) {
                    print 1;
                } else {
                    print 2;
                }
            }
        }
        """
        prog = parse(source)
        outer_if = prog.funcs[0].body.stmts[0]
        assert isinstance(outer_if, IfStmt)
        inner_if = outer_if.then_body.stmts[0]
        assert isinstance(inner_if, IfStmt)
        assert inner_if.else_body is not None
