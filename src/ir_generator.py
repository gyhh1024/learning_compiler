"""Lab 6: IR Generator — converts the typed AST to stack VM instructions.

Walks the AST and emits a linear sequence of IR instructions for the
stack-based virtual machine. Uses label-based control flow for if/while.

YOU NEED TO IMPLEMENT:
    - generate()     — entry point, emits program entry + all functions
    - _gen_func()    — emit a function's prologue, body, and safety halt
    - _gen_block()   — emit instructions for a block of statements
    - _gen_stmt()    — dispatch: emit instructions for one statement
    - _gen_expr()    — walk an expression tree, emit stack instructions
"""

from ast_nodes import *
from ir_ops import *


class IRGenerator:
    def __init__(self):
        self.label_counter = 0
        self.instructions: list[IR] = []

    # ============================================================
    #  PROVIDED: label generator
    # ============================================================

    def _new_label(self, prefix: str = "L") -> str:
        """Generate a unique label name, e.g. "L1", "L2", etc."""
        self.label_counter += 1
        return f"{prefix}{self.label_counter}"

    # ============================================================
    #  TODO: implement these methods
    # ============================================================

    def generate(self, program: Program) -> list[IR]:
        """Generate IR for an entire program.

        Steps:
        1. Emit Jmp("main") to jump to the entry point
        2. For each FuncDecl in program.funcs:
           - Emit a Label with the function's name
           - Call self._gen_func(func) to generate its body
        3. Return self.instructions

        Example output structure:
            Jmp main
            Label "fib"      ← _gen_func emits body here
            ...
            Label "main"     ← _gen_func emits body here
            ...
        """
        # TODO: YOUR CODE HERE (Lab 6)
        raise NotImplementedError("Lab 6: implement generate()")

    def _gen_func(self, func: FuncDecl) -> None:
        """Generate IR for a function body.

        Steps:
        1. For each parameter (in order):
           - Emit Store(param.name)  — parameters are passed on the stack
        2. Call self._gen_block(func.body)
        3. If the function's last instruction is NOT already a Ret or Halt,
           emit a Halt as a safety measure (prevents falling through to
           the next function).
        """
        # TODO: YOUR CODE HERE (Lab 6)
        raise NotImplementedError("Lab 6: implement _gen_func()")

    def _gen_block(self, block: Block) -> None:
        """Generate IR for a block: iterate over statements in order."""
        # TODO: YOUR CODE HERE (Lab 6)
        raise NotImplementedError("Lab 6: implement _gen_block()")

    def _gen_stmt(self, stmt: Stmt) -> None:
        """Generate IR for a single statement.

        - **VarDecl**: generate expression IR for the init value,
          then emit Store(name)

        - **Assign**: generate expression IR for the value,
          then emit Store(name)

        - **IfStmt**:
            if (cond) { then } else { else }
          becomes:
            <cond IR>          # result on stack
            Jmpf  else_label   # if false, skip to else
            <then IR>
            Jmp   end_label    # skip else
            Label else_label
            <else IR>
            Label end_label

        - **WhileStmt**:
            while (cond) { body }
          becomes:
            Label start_label
            <cond IR>
            Jmpf  end_label    # if false, exit loop
            <body IR>
            Jmp   start_label  # go back to check condition
            Label end_label

        - **ReturnStmt**:
          - If there's a value expression, generate its IR
          - Emit Ret()

        - **PrintStmt**: generate the value's IR, then emit Print()

        - **ExprStmt**: generate expression IR, then emit Pop() to discard

        - **Block**: just call _gen_block(block)
        """
        # TODO: YOUR CODE HERE (Lab 6)
        raise NotImplementedError("Lab 6: implement _gen_stmt()")

    def _gen_expr(self, expr: Expr) -> None:
        """Generate IR for an expression. Leaves the result on top of stack.

        - **IntegerLiteral**: emit Push(value)
        - **BoolLiteral**: emit Push(1) for true, Push(0) for false
        - **VarRef**: emit Load(name)
        - **BinaryExpr (arithmetic +,-,*,/,%)**:
            _gen_expr(left)
            _gen_expr(right)
            Emit the corresponding op: Add/Sub/Mul/Div/Mod
        - **BinaryExpr (comparison ==,!=,<,>,<=,>=)**:
            _gen_expr(left)
            _gen_expr(right)
            Emit: Eq/Ne/Lt/Gt/Le/Ge
        - **BinaryExpr (logical &&,||)**:
            _gen_expr(left)
            _gen_expr(right)
            Emit: And/Or
        - **UnaryExpr (-)**:
            emit Push(0)
            _gen_expr(operand)
            emit Sub()           # 0 - x = -x
        - **UnaryExpr (!)**:
            _gen_expr(operand)
            emit Push(0)
            emit Eq()            # x == 0 = !x (but note: 0 means false)
            # Actually: Push(1), then Sub, to compute 1 - x?
            # Better: emit Push(0), Eq gives 1 if x==0 else 0, which IS !x
            # Wait: for bools: 1= true, 0=false. !true(=1) should be 0.
            # Push(0) + Eq: 1==0 → 0. 0==0 → 1. That's correct!(!)
            #
            # Actually the spec uses integers for booleans. Let's do:
            # _gen_expr(operand), emit Not()
        - **FuncCall**:
            For each arg in expr.args:
                _gen_expr(arg)
            emit Call(expr.name)
        """
        # TODO: YOUR CODE HERE (Lab 6)
        raise NotImplementedError("Lab 6: implement _gen_expr()")
