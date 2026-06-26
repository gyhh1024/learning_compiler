"""Tests for Lab 7: Stack Virtual Machine.

These tests require ALL labs (1-6) to be completed, since they run
the full pipeline: source → tokens → AST → typed AST → IR → VM execution.

Run: pytest tests/test_vm.py -v
"""

import pytest
import io
import sys
from lexer import Lexer
from parser import Parser
from semantic import SemanticAnalyzer
from ir_generator import IRGenerator
from vm import VM, VMError


def _compile(source: str) -> VM:
    """Full compilation pipeline: source → VM ready to run."""
    lexer = Lexer(source)
    parser = Parser(lexer.tokenize())
    program = parser.parse_program()
    analyzer = SemanticAnalyzer()
    analyzer.analyze(program)
    gen = IRGenerator()
    instructions = gen.generate(program)
    return VM(instructions)


def _run_and_capture(source: str) -> list[str]:
    """Run a program and capture printed output as list of lines."""
    vm = _compile(source)
    captured = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = captured
    try:
        vm.run()
    finally:
        sys.stdout = old_stdout
    return captured.getvalue().strip().split('\n') if captured.getvalue().strip() else []


class TestBasicExecution:
    def test_print_integer(self):
        output = _run_and_capture("fn main() { print 42; }")
        assert output == ["42"]

    def test_print_expression(self):
        output = _run_and_capture("fn main() { print 1 + 2 * 3; }")
        assert output == ["7"]

    def test_print_multiple(self):
        source = """
        fn main() {
            print 1;
            print 2;
            print 3;
        }
        """
        output = _run_and_capture(source)
        assert output == ["1", "2", "3"]


class TestVariables:
    def test_variable_decl_and_use(self):
        source = """
        fn main() {
            x: int = 10;
            print x;
        }
        """
        output = _run_and_capture(source)
        assert output == ["10"]

    def test_variable_assignment(self):
        source = """
        fn main() {
            x: int = 0;
            x = 42;
            print x;
        }
        """
        output = _run_and_capture(source)
        assert output == ["42"]

    def test_multiple_variables(self):
        source = """
        fn main() {
            a: int = 10;
            b: int = 20;
            print a + b;
        }
        """
        output = _run_and_capture(source)
        assert output == ["30"]


class TestControlFlow:
    def test_if_true(self):
        source = """
        fn main() {
            if (true) { print 1; } else { print 2; }
        }
        """
        output = _run_and_capture(source)
        assert output == ["1"]

    def test_if_false(self):
        source = """
        fn main() {
            if (false) { print 1; } else { print 2; }
        }
        """
        output = _run_and_capture(source)
        assert output == ["2"]

    def test_if_with_comparison(self):
        source = """
        fn main() {
            if (5 > 3) { print 1; }
        }
        """
        output = _run_and_capture(source)
        assert output == ["1"]

    def test_while_loop_sum(self):
        source = """
        fn main() {
            i: int = 0;
            sum: int = 0;
            while (i < 5) {
                sum = sum + i;
                i = i + 1;
            }
            print sum;
        }
        """
        output = _run_and_capture(source)
        assert output == ["10"]  # 0+1+2+3+4 = 10

    def test_while_loop_countdown(self):
        source = """
        fn main() {
            n: int = 3;
            while (n > 0) {
                print n;
                n = n - 1;
            }
        }
        """
        output = _run_and_capture(source)
        assert output == ["3", "2", "1"]


class TestFunctions:
    def test_simple_call(self):
        source = """
        fn double(x: int) -> int { return x * 2; }
        fn main() { print double(21); }
        """
        output = _run_and_capture(source)
        assert output == ["42"]

    def test_factorial(self):
        source = """
        fn factorial(n: int) -> int {
            if (n == 0) { return 1; }
            return n * factorial(n - 1);
        }
        fn main() { print factorial(5); }
        """
        output = _run_and_capture(source)
        assert output == ["120"]

    def test_fibonacci(self):
        source = """
        fn fib(n: int) -> int {
            if (n < 2) { return n; }
            return fib(n - 1) + fib(n - 2);
        }
        fn main() { print fib(10); }
        """
        output = _run_and_capture(source)
        assert output == ["55"]

    def test_multi_arg_function(self):
        source = """
        fn add3(a: int, b: int, c: int) -> int {
            return a + b + c;
        }
        fn main() { print add3(1, 2, 3); }
        """
        output = _run_and_capture(source)
        assert output == ["6"]

    def test_nested_calls(self):
        source = """
        fn square(x: int) -> int { return x * x; }
        fn main() { print square(square(3)); }
        """
        output = _run_and_capture(source)
        assert output == ["81"]  # (3^2)^2 = 81


class TestBooleanLogic:
    def test_and_true_true(self):
        source = """
        fn main() {
            if (true && true) { print 1; }
        }
        """
        output = _run_and_capture(source)
        assert output == ["1"]

    def test_and_true_false(self):
        source = """
        fn main() {
            if (true && false) { print 1; } else { print 0; }
        }
        """
        output = _run_and_capture(source)
        assert output == ["0"]

    def test_or(self):
        source = """
        fn main() {
            if (false || true) { print 1; }
        }
        """
        output = _run_and_capture(source)
        assert output == ["1"]

    def test_not(self):
        source = """
        fn main() {
            if (!false) { print 1; }
        }
        """
        output = _run_and_capture(source)
        assert output == ["1"]


class TestArithmeticOps:
    def test_subtraction(self):
        output = _run_and_capture("fn main() { print 10 - 3; }")
        assert output == ["7"]

    def test_multiplication(self):
        output = _run_and_capture("fn main() { print 6 * 7; }")
        assert output == ["42"]

    def test_division(self):
        output = _run_and_capture("fn main() { print 15 / 4; }")
        assert output == ["3"]  # integer division

    def test_modulo(self):
        output = _run_and_capture("fn main() { print 15 % 4; }")
        assert output == ["3"]

    def test_negation(self):
        output = _run_and_capture("fn main() { print -5; }")
        assert output == ["-5"]


class TestVMErrors:
    def test_stack_underflow_detected(self):
        """Test that VMError is raised for stack underflow."""
        from ir_ops import Push, Pop, Halt
        from vm import VM
        vm = VM([Push(1), Pop(), Pop()])  # second Pop on empty stack
        with pytest.raises(VMError, match="underflow"):
            vm.run()
