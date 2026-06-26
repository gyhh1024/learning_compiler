"""Main compiler driver: orchestrates the full pipeline."""

import sys
from lexer import Lexer
from parser import Parser
from symbol_table import SymbolTable
from semantic import SemanticAnalyzer
from ir_generator import IRGenerator
from vm import VM


def compile_and_run(source: str, debug: bool = False) -> None:
    """Compile MiniLang source code and execute it on the VM."""
    # Lexing
    lexer = Lexer(source)
    tokens = lexer.tokenize()

    if debug:
        print("=== Tokens ===")
        for t in tokens:
            if t.type.name != "EOF":
                print(f"  {t}")

    # Parsing
    parser = Parser(tokens)
    program = parser.parse_program()

    if debug:
        from ast_nodes import Program
        print("\n=== AST ===")
        _print_ast(program)

    # Semantic analysis
    semantic = SemanticAnalyzer()
    semantic.analyze(program)

    # IR generation
    ir_gen = IRGenerator()
    instructions = ir_gen.generate(program)

    if debug:
        print("\n=== IR ===")
        for i, inst in enumerate(instructions):
            print(f"  {i:3d}: {inst}")

    # Execution
    vm = VM(instructions)
    vm.run()


def _print_ast(program):
    """Pretty-print AST nodes (simplified)."""
    from ast_nodes import (FuncDecl, Block, VarDecl, Assign, IfStmt,
                            WhileStmt, ReturnStmt, PrintStmt, ExprStmt,
                            BinaryExpr, UnaryExpr, FuncCall, VarRef,
                            IntegerLiteral, BoolLiteral)

    def print_node(node, indent=0):
        prefix = "  " * indent
        if node.__class__.__name__ == "Program":
            for f in node.funcs:
                print_node(f, indent)
        elif isinstance(node, FuncDecl):
            params = ", ".join(f"{p.name}:{p.type_name}" for p in node.params)
            print(f"{prefix}fn {node.name}({params}) -> {node.return_type}")
            print_node(node.body, indent + 1)
        elif isinstance(node, Block):
            print(f"{prefix}Block")
            for s in node.stmts:
                print_node(s, indent + 1)
        elif isinstance(node, VarDecl):
            print(f"{prefix}var {node.name}:{node.type_name} = ", end="")
            print_node(node.init, 0)
        elif isinstance(node, Assign):
            print(f"{prefix}{node.name} = ", end="")
            print_node(node.value, 0)
        elif isinstance(node, IfStmt):
            print(f"{prefix}if (", end="")
            print_node(node.cond, 0)
            print(f"{prefix})")
            print_node(node.then_body, indent + 1)
            if node.else_body:
                print(f"{prefix}else")
                print_node(node.else_body, indent + 1)
        elif isinstance(node, WhileStmt):
            print(f"{prefix}while (", end="")
            print_node(node.cond, 0)
            print(f"{prefix})")
            print_node(node.body, indent + 1)
        elif isinstance(node, ReturnStmt):
            print(f"{prefix}return", end="")
            if node.value:
                print(" ", end="")
                print_node(node.value, 0)
            else:
                print()
        elif isinstance(node, PrintStmt):
            print(f"{prefix}print ", end="")
            print_node(node.value, 0)
        elif isinstance(node, ExprStmt):
            print(f"{prefix}expr: ", end="")
            print_node(node.expr, 0)
        elif isinstance(node, BinaryExpr):
            print(f"({node.op} ", end="")
            print_node(node.left, 0)
            print(" ", end="")
            print_node(node.right, 0)
            print(")", end="")
        elif isinstance(node, UnaryExpr):
            print(f"({node.op} ", end="")
            print_node(node.operand, 0)
            print(")", end="")
        elif isinstance(node, FuncCall):
            args = ", ".join(str(a) for a in node.args)
            print(f"call {node.name}({args})", end="")
        elif isinstance(node, VarRef):
            print(f"var<{node.name}>", end="")
        elif isinstance(node, IntegerLiteral):
            print(f"int<{node.value}>", end="")
        elif isinstance(node, BoolLiteral):
            print(f"bool<{node.value}>", end="")
        else:
            print(f"<?{type(node).__name__}>", end="")
        if indent == 0:
            print()

    print_node(program)


def main():
    if len(sys.argv) < 2:
        print("Usage: python compiler.py <source_file> [--debug]")
        sys.exit(1)

    filepath = sys.argv[1]
    debug = "--debug" in sys.argv

    with open(filepath) as f:
        source = f.read()

    compile_and_run(source, debug)


if __name__ == "__main__":
    main()
