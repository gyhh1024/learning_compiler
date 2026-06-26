"""Lab 2-4: Recursive Descent Parser for MiniLang.

Converts a token stream into an Abstract Syntax Tree (AST).

YOU NEED TO IMPLEMENT:
    Lab 2 (Expression Parsing — Pratt parser):
        - parse_expression()
        - _parse_precedence(precedence)
        - _parse_primary()
        - _get_precedence(token)

    Lab 3 (Statement Parsing — Recursive Descent):
        - parse_statement()
        - _parse_block()
        - _parse_var_decl()
        - _parse_if()
        - _parse_while()
        - _parse_return()
        - _parse_print()

    Lab 4 (Top-Level Parsing):
        - parse_program()
        - _parse_func_decl()
        - _parse_params()
"""

from tokens import Token, TokenType
from ast_nodes import *


class ParseError(Exception):
    def __init__(self, message: str, token: Token):
        super().__init__(
            f"{message} at line {token.line}, col {token.col}: '{token.lexeme}'"
        )
        self.token = token


# ---- Precedence levels (lowest to highest) ----
PREC_NONE = 0
PREC_ASSIGN = 1
PREC_OR = 2
PREC_AND = 3
PREC_EQ = 4       # == !=
PREC_COMPARE = 5  # < > <= >=
PREC_TERM = 6     # + -
PREC_FACTOR = 7   # * / %
PREC_UNARY = 8    # - ! (prefix)
PREC_CALL = 9     # func()


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ============================================================
    #  PROVIDED: token helpers — you don't need to modify these
    # ============================================================

    def _peek(self) -> Token:
        """Return the current token without consuming it."""
        return self.tokens[self.pos]

    def _advance(self) -> Token:
        """Consume and return the current token."""
        token = self.tokens[self.pos]
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
        return token

    def _check(self, *types: TokenType) -> bool:
        """Check if current token matches any of the given types."""
        return self._peek().type in types

    def _match(self, *types: TokenType) -> bool:
        """If current token matches, consume it and return True."""
        if self._check(*types):
            self._advance()
            return True
        return False

    def _consume(self, ttype: TokenType, error_msg: str) -> Token:
        """Consume the current token if it matches ttype, else raise error."""
        if self._check(ttype):
            return self._advance()
        raise ParseError(error_msg, self._peek())

    # ============================================================
    #  LAB 2 TODO: Expression Parsing (Pratt parser)
    # ============================================================

    def parse_expression(self) -> Expr:
        """Parse an expression starting at the lowest precedence level.

        Simply delegates to _parse_precedence(PREC_ASSIGN).
        """
        # TODO: YOUR CODE HERE (Lab 2)
        raise NotImplementedError("Lab 2: implement parse_expression()")

    def _parse_precedence(self, precedence: int) -> Expr:
        """Core Pratt parser loop.

        1. Parse a prefix expression:
           - Call _parse_primary() to get the left-hand side
        2. While the next token is a binary operator with precedence >=
           the given precedence:
           - Consume the operator token
           - Recursively parse the right-hand side at (operator_precedence + 1)
             for left-associative operators
           - Wrap left and right into a BinaryExpr, update left
        3. Return the final expression.

        Args:
            precedence: minimum precedence needed to consume an operator

        Returns:
            The parsed expression tree.
        """
        # TODO: YOUR CODE HERE (Lab 2)
        raise NotImplementedError("Lab 2: implement _parse_precedence()")

    def _parse_primary(self) -> Expr:
        """Parse a primary (atomic) expression.

        This is the "prefix handler" in Pratt parsing. Check the current token:

        - INTEGER → return IntegerLiteral(int(token.lexeme))
        - TRUE / FALSE → return BoolLiteral(token.type == TokenType.TRUE)
        - IDENT → if followed by '(', it's a function call;
                   otherwise return VarRef(token.lexeme)
        - LPAREN → parse expression inside, then consume RPAREN
        - MINUS → consume, parse unary at PREC_UNARY, return UnaryExpr("-", operand)
        - NOT → consume, parse unary at PREC_UNARY, return UnaryExpr("!", operand)
        - Otherwise → raise ParseError

        Returns:
            An expression node (IntegerLiteral, BoolLiteral, VarRef,
            FuncCall, UnaryExpr, or a parenthesized sub-expression).
        """
        # TODO: YOUR CODE HERE (Lab 2)
        raise NotImplementedError("Lab 2: implement _parse_primary()")

    def _get_precedence(self, token: Token) -> int:
        """Return the precedence level for a binary operator token.

        Mapping:
            || → PREC_OR        (lowest)
            && → PREC_AND
            ==, != → PREC_EQ
            <, >, <=, >= → PREC_COMPARE
            +, - → PREC_TERM
            *, /, % → PREC_FACTOR   (highest)

        Returns PREC_NONE if the token is not a binary operator.
        """
        # TODO: YOUR CODE HERE (Lab 2)
        raise NotImplementedError("Lab 2: implement _get_precedence()")

    # ============================================================
    #  LAB 3 TODO: Statement Parsing
    # ============================================================

    def parse_statement(self) -> Stmt:
        """Parse a single statement based on the current token type.

        Dispatch rules (check self._peek().type):
        - LBRACE → _parse_block()
        - IF → _parse_if()
        - WHILE → _parse_while()
        - RETURN → _parse_return()
        - PRINT → _parse_print()
        - IDENT followed by ':' → _parse_var_decl()
        - IDENT followed by '=' → assignment: parse IDENT, '=', expr, ';'
        - Otherwise → expression statement: parse expr, then ';'

        Returns:
            A statement node (Block, IfStmt, WhileStmt, ReturnStmt,
            PrintStmt, VarDecl, Assign, or ExprStmt).
        """
        # TODO: YOUR CODE HERE (Lab 3)
        raise NotImplementedError("Lab 3: implement parse_statement()")

    def _parse_block(self) -> Block:
        """Parse a block: '{' statement* '}'.

        1. Consume LBRACE
        2. While not RBRACE and not EOF, parse statements via parse_statement()
        3. Consume RBRACE
        4. Return Block(stmts)
        """
        # TODO: YOUR CODE HERE (Lab 3)
        raise NotImplementedError("Lab 3: implement _parse_block()")

    def _parse_var_decl(self) -> VarDecl:
        """Parse a variable declaration: IDENT ':' type '=' expr ';'.

        1. Consume IDENT (the variable name)
        2. Consume ':'
        3. Consume INT_TYPE or BOOL_TYPE (the type)
        4. Consume '='
        5. Parse the initializer expression
        6. Consume ';'
        7. Return VarDecl(name, type_name, init)
        """
        # TODO: YOUR CODE HERE (Lab 3)
        raise NotImplementedError("Lab 3: implement _parse_var_decl()")

    def _parse_if(self) -> IfStmt:
        """Parse an if statement: 'if' '(' expr ')' block ('else' block)?.

        1. Consume IF
        2. Consume '('
        3. Parse the condition expression
        4. Consume ')'
        5. Parse the then-block
        6. If ELSE token follows, parse the else-block
        7. Return IfStmt(cond, then_body, else_body)
        """
        # TODO: YOUR CODE HERE (Lab 3)
        raise NotImplementedError("Lab 3: implement _parse_if()")

    def _parse_while(self) -> WhileStmt:
        """Parse a while loop: 'while' '(' expr ')' block.

        1. Consume WHILE
        2. Consume '('
        3. Parse the condition expression
        4. Consume ')'
        5. Parse the body block
        6. Return WhileStmt(cond, body)
        """
        # TODO: YOUR CODE HERE (Lab 3)
        raise NotImplementedError("Lab 3: implement _parse_while()")

    def _parse_return(self) -> ReturnStmt:
        """Parse a return statement: 'return' expr? ';'.

        1. Consume RETURN
        2. If next token is not ';', parse an expression (the return value)
        3. Consume ';'
        4. Return ReturnStmt(value)
        """
        # TODO: YOUR CODE HERE (Lab 3)
        raise NotImplementedError("Lab 3: implement _parse_return()")

    def _parse_print(self) -> PrintStmt:
        """Parse a print statement: 'print' expr ';'.

        1. Consume PRINT
        2. Parse the expression to print
        3. Consume ';'
        4. Return PrintStmt(value)
        """
        # TODO: YOUR CODE HERE (Lab 3)
        raise NotImplementedError("Lab 3: implement _parse_print()")

    # ============================================================
    #  LAB 4 TODO: Top-Level / Function Parsing
    # ============================================================

    def parse_program(self) -> Program:
        """Parse a complete program: function declarations until EOF.

        1. Create an empty Program
        2. While not EOF, call _parse_func_decl() and add to program.funcs
        3. Return the Program
        """
        # TODO: YOUR CODE HERE (Lab 4)
        raise NotImplementedError("Lab 4: implement parse_program()")

    def _parse_func_decl(self) -> FuncDecl:
        """Parse a function declaration:

            'fn' IDENT '(' params ')' '->' type block

        1. Consume FN
        2. Consume IDENT (func name)
        3. Consume '('
        4. If not ')', parse params via _parse_params()
        5. Consume ')'
        6. If ARROW follows, consume it, then consume the return type
        7. Parse the body block
        8. Return FuncDecl(name, params, return_type, body)
        """
        # TODO: YOUR CODE HERE (Lab 4)
        raise NotImplementedError("Lab 4: implement _parse_func_decl()")

    def _parse_params(self) -> list[Param]:
        """Parse parameter list: IDENT ':' type (',' IDENT ':' type)*.

        1. Create empty list
        2. Parse: IDENT ':' type → add Param(name, type)
        3. While there's a ',', consume it and parse another param
        4. Return the list
        """
        # TODO: YOUR CODE HERE (Lab 4)
        raise NotImplementedError("Lab 4: implement _parse_params()")
