"""Tests for Lab 6: IR Generation.

Run: pytest tests/test_ir.py -v
"""

import pytest
from lexer import Lexer
from parser import Parser
from semantic import SemanticAnalyzer
from ir_generator import IRGenerator
from ir_ops import *


def _gen_ir(source: str) -> list[IR]:
    """Full pipeline through IR generation (requires Labs 1-5 complete)."""
    lexer = Lexer(source)
    parser = Parser(lexer.tokenize())
    program = parser.parse_program()
    analyzer = SemanticAnalyzer()
    analyzer.analyze(program)
    gen = IRGenerator()
    return gen.generate(program)


class TestArithmeticIR:
    def test_simple_add(self):
        source = """
        fn main() { print 1 + 2; }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Push) and i.value == 1 for i in ir)
        assert any(isinstance(i, Push) and i.value == 2 for i in ir)
        assert any(isinstance(i, Add) for i in ir)
        assert any(isinstance(i, Print) for i in ir)

    def test_expression_sequence(self):
        source = """
        fn main() { print 3 * 4 + 2; }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Mul) for i in ir)
        assert any(isinstance(i, Add) for i in ir)

    def test_subtraction_and_division(self):
        source = """
        fn main() { print 10 - 4 / 2; }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Sub) for i in ir)
        assert any(isinstance(i, Div) for i in ir)


class TestControlFlowIR:
    def test_if_statement_has_jumps(self):
        source = """
        fn main() {
            if (true) { print 1; } else { print 2; }
        }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Jmpf) for i in ir)
        assert any(isinstance(i, Jmp) for i in ir)

    def test_while_loop_has_jumps(self):
        source = """
        fn main() {
            while (true) { print 1; }
        }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Jmpf) for i in ir)
        assert any(isinstance(i, Jmp) for i in ir)


class TestFunctionIR:
    def test_call_instruction(self):
        source = """
        fn add(a: int, b: int) -> int { return a + b; }
        fn main() { print add(3, 4); }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Call) and i.name == "add" for i in ir)

    def test_ret_instruction(self):
        source = """
        fn add(a: int, b: int) -> int { return a + b; }
        fn main() { print add(3, 4); }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Ret) for i in ir)

    def test_entry_jump_to_main(self):
        source = """
        fn main() { print 42; }
        """
        ir = _gen_ir(source)
        assert isinstance(ir[0], Jmp)
        assert ir[0].label == "main"

    def test_function_labels(self):
        source = """
        fn main() { print 1; }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Label) and i.name == "main" for i in ir)

    def test_parameter_stores(self):
        source = """
        fn add(a: int, b: int) -> int { return a + b; }
        fn main() { print add(1, 2); }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Store) and i.name == "a" for i in ir)
        assert any(isinstance(i, Store) and i.name == "b" for i in ir)


class TestVariableIR:
    def test_store_and_load(self):
        source = """
        fn main() {
            x: int = 42;
            print x;
        }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Store) and i.name == "x" for i in ir)
        assert any(isinstance(i, Load) and i.name == "x" for i in ir)

    def test_assign_generates_store(self):
        source = """
        fn main() {
            x: int = 0;
            x = 5;
        }
        """
        ir = _gen_ir(source)
        stores = [i for i in ir if isinstance(i, Store) and i.name == "x"]
        assert len(stores) == 2


class TestFullProgramsIR:
    def test_factorial_ir(self):
        source = """
        fn factorial(n: int) -> int {
            if (n == 0) { return 1; }
            return n * factorial(n - 1);
        }
        fn main() { print factorial(5); }
        """
        ir = _gen_ir(source)
        assert any(isinstance(i, Call) and i.name == "factorial" for i in ir)
        assert any(isinstance(i, Label) and i.name == "main" for i in ir)

    def test_fibonacci_ir(self):
        source = """
        fn fib(n: int) -> int {
            if (n < 2) { return n; }
            return fib(n - 1) + fib(n - 2);
        }
        fn main() { print fib(10); }
        """
        ir = _gen_ir(source)
        assert len(ir) > 0
        # should have at least one recursive call
        assert any(isinstance(i, Call) and i.name == "fib" for i in ir)
