"""AST node definitions for MiniLang."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Param:
    name: str
    type_name: str  # "int" | "bool"


@dataclass
class Expr:
    """Base class for expressions."""
    pass


@dataclass
class IntegerLiteral(Expr):
    value: int


@dataclass
class BoolLiteral(Expr):
    value: bool


@dataclass
class VarRef(Expr):
    name: str


@dataclass
class BinaryExpr(Expr):
    left: Expr
    op: str   # "+", "-", "*", "/", "%", "==", "!=", "<", ">", "<=", ">=", "&&", "||"
    right: Expr


@dataclass
class UnaryExpr(Expr):
    op: str    # "-", "!"
    operand: Expr


@dataclass
class FuncCall(Expr):
    name: str
    args: list[Expr] = field(default_factory=list)


@dataclass
class Stmt:
    """Base class for statements."""
    pass


@dataclass
class VarDecl(Stmt):
    name: str
    type_name: str
    init: Expr


@dataclass
class Assign(Stmt):
    name: str
    value: Expr


@dataclass
class Block(Stmt):
    stmts: list[Stmt] = field(default_factory=list)


@dataclass
class IfStmt(Stmt):
    cond: Expr
    then_body: Block
    else_body: Optional[Block] = None


@dataclass
class WhileStmt(Stmt):
    cond: Expr
    body: Block


@dataclass
class ReturnStmt(Stmt):
    value: Optional[Expr] = None


@dataclass
class PrintStmt(Stmt):
    value: Expr


@dataclass
class ExprStmt(Stmt):
    expr: Expr


@dataclass
class FuncDecl:
    name: str
    params: list[Param] = field(default_factory=list)
    return_type: str = "int"
    body: Block = field(default_factory=Block)


@dataclass
class Program:
    funcs: list[FuncDecl] = field(default_factory=list)
