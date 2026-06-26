"""Lab 7: Stack Virtual Machine — executes IR instructions.

The VM is a simple fetch-decode-execute loop operating on a stack
and a variable store. It's the final stage of the compiler pipeline.

YOU NEED TO IMPLEMENT:
    - __init__()   — initialize VM state (ip, stack, variables, call_stack)
    - run()        — the main fetch-decode-execute loop
    - _execute()   — dispatch and execute a single instruction
"""

from ir_ops import *
import sys


class VMError(Exception):
    def __init__(self, message: str):
        super().__init__(message)


class VM:
    def __init__(self, instructions: list[IR]):
        """Initialize the VM state.

        Set up these attributes:
        - self.instructions: the IR instruction list
        - self.ip: instruction pointer — index into instructions, starts at 0
        - self.stack: operand stack — a Python list (append = push, pop = pop)
        - self.variables: a *stack* of variable scopes (list of dicts).
          self.variables[-1] is the current scope. Push a new empty
          dict {} on CALL, pop it on RET. This prevents recursive
          function calls from overwriting each other's variables.
        - self.call_stack: list of return addresses (ip values)
        """
        # TODO: YOUR CODE HERE (Lab 7)
        raise NotImplementedError("Lab 7: implement __init__()")

    # ============================================================
    #  TODO: implement run() and _execute()
    # ============================================================

    def run(self) -> None:
        """Main VM loop: fetch, decode, execute.

        while self.ip < len(self.instructions):
            inst = self.instructions[self.ip]
            self._execute(inst)

        The loop ends when a Halt instruction sets ip beyond the list,
        or when ip naturally advances past the last instruction.
        """
        # TODO: YOUR CODE HERE (Lab 7)
        raise NotImplementedError("Lab 7: implement run()")

    def _execute(self, inst: IR) -> None:
        """Execute a single IR instruction. Dispatch by type.

        Stack Operations:
        - Push(value): self._push(inst.value)
        - Pop(): self._pop()

        Arithmetic (pop b first, then a; push a op b):
        - Add: push a + b
        - Sub: push a - b
        - Mul: push a * b
        - Div: push a // b  (integer division — use // not /)
        - Mod: push a % b

        Comparison (pop b, pop a; push 1 if true, 0 if false):
        - Eq: push a == b
        - Ne: push a != b
        - Lt: push a < b
        - Gt: push a > b
        - Le: push a <= b
        - Ge: push a >= b

        Logical:
        - And: pop b, pop a; push a and b
        - Or:  pop b, pop a; push a or b
        - Not: pop a; push not a

        Control:
        - Jmp(label): set self.ip = self._find_label(label)
        - Jmpf(label): pop top; if value is falsy (0 or False),
                        set self.ip = self._find_label(label)

        Functions:
        - Call(name): push self.ip (return address) onto call_stack,
                       push a new empty dict {} onto self.variables,
                       then set self.ip = self._find_label(name)
        - Ret(): pop the top scope from self.variables,
                 pop return address from call_stack,
                 set self.ip to that address

        Variables:
        - Load(name): search self.variables from innermost to
                       outermost scope; push the value if found.
                       Raise VMError if not found in any scope.
        - Store(name): pop top of operand stack, store in the
                        CURRENT (innermost) scope: self.variables[-1]

        I/O:
        - Print: pop top and print it
        - Halt: set self.ip = len(self.instructions) to break the loop

        Label: no-op (just a marker for jumps)

        IMPORTANT: After executing most instructions, increment self.ip by 1.
        EXCEPT: Jmp, Jmpf (when jumping), Call, and Ret set ip directly.
        """
        # TODO: YOUR CODE HERE (Lab 7)
        raise NotImplementedError("Lab 7: implement _execute()")

    # ============================================================
    #  PROVIDED: helper methods
    # ============================================================

    def _find_label(self, name: str) -> int:
        """Find the index of a Label instruction with the given name."""
        for i, inst in enumerate(self.instructions):
            if isinstance(inst, Label) and inst.name == name:
                return i
        raise VMError(f"Label not found: {name}")

    def _push(self, value):
        self.stack.append(value)

    def _pop(self):
        if not self.stack:
            raise VMError("Stack underflow — pop from empty stack")
        return self.stack.pop()
