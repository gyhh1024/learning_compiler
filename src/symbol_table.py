"""Lab 5: Symbol Table — manages scopes and symbol information.

The symbol table tracks all declared names (variables, parameters, functions)
and their types across nested scopes.

YOU NEED TO IMPLEMENT:
    - enter_scope()  — push a new, empty scope
    - exit_scope()   — pop the current scope
    - define()       — add a symbol to the current scope
    - resolve()      — look up a symbol across all visible scopes
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Symbol:
    name: str
    type_name: str        # "int" | "bool"
    kind: str             # "param" | "var" | "func"
    param_types: list[str] = field(default_factory=list)  # for functions


class SemanticError(Exception):
    def __init__(self, message: str):
        super().__init__(message)


class SymbolTable:
    def __init__(self):
        # Stack of scopes. Each scope is a dict mapping name → Symbol.
        # The first scope (index 0) is the global scope.
        # New scopes are pushed on top and popped when exiting a block/function.
        self.scopes: list[dict[str, Symbol]] = []

    # ============================================================
    #  TODO: implement these four methods
    # ============================================================

    def enter_scope(self):
        """Push a new, empty dict onto the scope stack.

        This is called when entering a function body or a nested block.
        New symbols defined at this level go into the new scope.
        Variables in outer scopes remain visible (via resolve()).
        """
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement enter_scope()")

    def exit_scope(self):
        """Pop the topmost scope off the scope stack.

        After this, symbols defined in that scope are no longer accessible.
        Raises an error if trying to exit the global scope (stack would be empty).
        """
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement exit_scope()")

    def define(self, name: str, type_name: str, kind: str,
               param_types: list[str] = None) -> Symbol:
        """Add a new symbol to the CURRENT (innermost) scope.

        Args:
            name:       the symbol's name
            type_name:  "int" or "bool"
            kind:       "func", "param", or "var"
            param_types: list of type strings (for functions only)

        Returns:
            The created Symbol object.

        Raises:
            SemanticError if a symbol with the same name already exists
            in the *current* scope (shadowing outer scopes is OK).
        """
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement define()")

    def resolve(self, name: str) -> Optional[Symbol]:
        """Look up a symbol by name across all visible scopes.

        Search from innermost scope (end of list) to outermost (index 0).
        This is what makes inner variables "shadow" outer ones.

        Args:
            name: the symbol name to look up.

        Returns:
            The Symbol if found, None if not found in any scope.
        """
        # TODO: YOUR CODE HERE (Lab 5)
        raise NotImplementedError("Lab 5: implement resolve()")
