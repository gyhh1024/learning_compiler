"""Lab 5: Semantic Analyzer — type checking and symbol resolution.

Walks the AST to:
1. Build a symbol table recording all declarations
2. Resolve all variable/function references
3. Check type compatibility of expressions and assignments

YOU NEED TO IMPLEMENT:
    - analyze()          — entry point, two-pass analysis
    - _check_func_decl() — check a single function
    - _check_block()     — check a block of statements in order
    - _check_stmt()      — dispatch: check any statement
    - _check_expr()      — check an expression and return its type
"""

from ast_nodes import *
from symbol_table import SymbolTable, Symbol, SemanticError


class SemanticAnalyzer:
    def __init__(self):
        self.symbols = SymbolTable()
        self.errors: list[str] = []
        self._current_func_return: str | None = None

    # ============================================================
    #  TODO: implement these methods
    # ============================================================

    def analyze(self, program: Program) -> None:
        """Run semantic analysis on the entire program.

        Two-pass approach:
        PASS 1 — Collect function signatures:
            For each FuncDecl in program.funcs:
                - define() it in the global scope as kind="func"
                - param_types = [p.type_name for p in func.params]

        PASS 2 — Check function bodies:
            For each FuncDecl in program.funcs:
                - _check_func_decl(func)

        Validation:
            - After both passes, verify that a function named "main" exists
            - If self.errors is not empty, raise SemanticError with all messages

        This two-pass design enables forward references:
            fn foo() { bar(); }
            fn bar() { ... }
        Both "foo" and "bar" are known before checking bodies.
        """
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement analyze()")

    def _check_func_decl(self, func: FuncDecl) -> None:
        """Check a function declaration body.

        Steps:
        1. enter_scope()
        2. Define each parameter as kind="param" in the new scope
        3. Set self._current_func_return = func.return_type
        4. Call _check_block(func.body)
        5. exit_scope()
        """
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement _check_func_decl()")

    def _check_block(self, block: Block) -> None:
        """Check each statement in the block, in order."""
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement _check_block()")

    def _check_stmt(self, stmt: Stmt) -> None:
        """Check a single statement. Dispatch based on its type.

        - VarDecl:
            - Check the init expression, get its type
            - Verify the type matches the declared type
            - define() the variable in the current scope

        - Assign:
            - Check the value expression
            - resolve() the variable name (must exist)
            - Verify the type is compatible

        - IfStmt:
            - Check the condition expression (must be bool)
            - Check the then_body
            - If there's an else_body, check it too

        - WhileStmt:
            - Check the condition expression (must be bool)
            - Check the body

        - ReturnStmt:
            - If there's a value:
                - Check it, get its type
                - Verify it matches self._current_func_return
            - If no value and _current_func_return is not None:
                - Type error (missing return value)

        - PrintStmt:
            - Check the value expression (any type is OK)

        - ExprStmt:
            - Check the expression (discard the result type)

        - Block:
            - enter_scope(), _check_block(block), exit_scope()
            - Yes, blocks create new scopes in MiniLang!
        """
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement _check_stmt()")

    def _check_expr(self, expr: Expr) -> str:
        """Check an expression and return its type ("int" or "bool").

        - IntegerLiteral → "int"
        - BoolLiteral → "bool"
        - VarRef:
            - resolve() the name
            - Error if not found: "Undefined variable '{name}'"

        - BinaryExpr (arithmetic: +, -, *, /, %):
            - Both operands must be "int", result is "int"

        - BinaryExpr (comparison: ==, !=, <, >, <=, >=):
            - Both operands must be the same type, result is "bool"

        - BinaryExpr (logical: &&, ||):
            - Both operands must be "bool", result is "bool"

        - UnaryExpr (-):
            - Operand must be "int", result is "int"

        - UnaryExpr (!):
            - Operand must be "bool", result is "bool"

        - FuncCall:
            - resolve() the function name
            - Error if not found
            - Error if wrong number of arguments
            - Check each argument; verify type matches parameter type
            - Return the function's return type

        For type errors: append a message to self.errors and return "int"
        as a fallback so analysis can continue.
        """
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement _check_expr()")

    # ============================================================
    #  PROVIDED: helper
    # ============================================================

    def _error(self, msg: str):
        """Record an error message."""
        self.errors.append(msg)
