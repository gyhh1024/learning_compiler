"""Tests for Lab 5: Semantic Analysis.

Run: pytest tests/test_semantic.py -v
"""

import pytest
from lexer import Lexer
from parser import Parser
from semantic import SemanticAnalyzer, SemanticError
from symbol_table import SymbolTable, Symbol, SemanticError as SymError


# ---- Symbol Table Unit Tests ----

class TestSymbolTable:
    def test_define_and_resolve(self):
        st = SymbolTable()
        st.enter_scope()
        st.define("x", "int", "var")
        sym = st.resolve("x")
        assert sym is not None
        assert sym.name == "x"
        assert sym.type_name == "int"
        assert sym.kind == "var"

    def test_nested_scopes_shadow(self):
        st = SymbolTable()
        st.enter_scope()       # global
        st.define("x", "int", "var")
        st.enter_scope()       # inner
        st.define("x", "bool", "var")
        sym = st.resolve("x")
        assert sym.type_name == "bool"  # inner shadows outer
        st.exit_scope()
        sym = st.resolve("x")
        assert sym.type_name == "int"   # back to outer

    def test_duplicate_in_same_scope(self):
        st = SymbolTable()
        st.enter_scope()
        st.define("x", "int", "var")
        with pytest.raises(SymError):
            st.define("x", "bool", "var")

    def test_resolve_undefined(self):
        st = SymbolTable()
        st.enter_scope()
        assert st.resolve("missing") is None

    def test_define_function(self):
        st = SymbolTable()
        st.enter_scope()
        sym = st.define("add", "int", "func", param_types=["int", "int"])
        assert sym.kind == "func"
        assert sym.param_types == ["int", "int"]

    def test_deeply_nested_scopes(self):
        st = SymbolTable()
        st.enter_scope()
        st.define("a", "int", "var")
        st.enter_scope()
        st.define("b", "bool", "var")
        st.enter_scope()
        st.define("c", "int", "var")
        assert st.resolve("a").type_name == "int"
        assert st.resolve("b").type_name == "bool"
        assert st.resolve("c").type_name == "int"
        st.exit_scope()
        assert st.resolve("c") is None


# ---- Semantic Analyzer Integration Tests ----

def _analyze(source: str):
    """Helper: lex → parse → semantic analyze."""
    lexer = Lexer(source)
    parser = Parser(lexer.tokenize())
    program = parser.parse_program()
    analyzer = SemanticAnalyzer()
    analyzer.analyze(program)
    return program


class TestSemanticValid:
    def test_simple_var_decl(self):
        _analyze("fn main() { x: int = 5; }")

    def test_bool_var_decl(self):
        _analyze("fn main() { flag: bool = true; }")

    def test_function_call(self):
        source = """
        fn add(a: int, b: int) -> int { return a + b; }
        fn main() { print add(1, 2); }
        """
        _analyze(source)

    def test_recursive_function(self):
        source = """
        fn fib(n: int) -> int {
            if (n < 2) { return n; }
            return fib(n - 1) + fib(n - 2);
        }
        fn main() { print fib(10); }
        """
        _analyze(source)

    def test_forward_reference(self):
        """A can call B even though B is defined after A."""
        source = """
        fn foo() -> int { return bar(); }
        fn bar() -> int { return 42; }
        fn main() { print foo(); }
        """
        _analyze(source)

    def test_nested_blocks_and_scopes(self):
        source = """
        fn main() {
            x: int = 1;
            {
                y: int = 2;
                print x + y;
            }
            {
                y: int = 3;
                print x + y;
            }
        }
        """
        _analyze(source)

    def test_if_else_type_checking(self):
        source = """
        fn main() {
            if (true) { print 1; } else { print 2; }
        }
        """
        _analyze(source)

    def test_while_condition_must_be_bool(self):
        source = """
        fn main() {
            x: int = 0;
            while (x < 10) { x = x + 1; }
        }
        """
        _analyze(source)

    def test_comparison_operators(self):
        source = """
        fn main() {
            a: int = 5;
            b: int = 10;
            if (a == b) { print 1; }
            if (a != b) { print 2; }
            if (a < b) { print 3; }
            if (a > b) { print 4; }
        }
        """
        _analyze(source)


class TestSemanticErrors:
    def test_undefined_variable(self):
        with pytest.raises(SemanticError, match="Undefined"):
            _analyze("fn main() { print x; }")

    def test_type_mismatch_in_var_decl(self):
        with pytest.raises(SemanticError):
            _analyze("fn main() { x: int = true; }")

    def test_wrong_arg_count(self):
        source = """
        fn f(a: int) -> int { return a; }
        fn main() { print f(1, 2); }
        """
        with pytest.raises(SemanticError):
            _analyze(source)

    def test_no_main_function(self):
        with pytest.raises(SemanticError, match="main"):
            _analyze("fn helper() -> int { return 1; }")

    def test_return_type_mismatch(self):
        source = """
        fn f() -> int { return true; }
        fn main() { print f(); }
        """
        with pytest.raises(SemanticError):
            _analyze(source)

    def test_undefined_function(self):
        with pytest.raises(SemanticError):
            _analyze("fn main() { print missing(); }")

    def test_if_condition_not_bool(self):
        source = """
        fn main() {
            if (42) { print 1; }
        }
        """
        with pytest.raises(SemanticError):
            _analyze(source)

    def test_while_condition_not_bool(self):
        source = """
        fn main() {
            while (1) { print 1; }
        }
        """
        with pytest.raises(SemanticError):
            _analyze(source)

    def test_arithmetic_on_bool(self):
        source = """
        fn main() {
            print true + false;
        }
        """
        with pytest.raises(SemanticError):
            _analyze(source)

    def test_negate_bool(self):
        source = """
        fn main() {
            print -true;
        }
        """
        with pytest.raises(SemanticError):
            _analyze(source)

    def test_not_on_int(self):
        source = """
        fn main() {
            print !42;
        }
        """
        with pytest.raises(SemanticError):
            _analyze(source)
