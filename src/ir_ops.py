"""IR instruction definitions for the stack virtual machine."""

from dataclasses import dataclass


class IR:
    """Base class for IR instructions."""
    pass


@dataclass
class Push(IR):
    value: int


@dataclass
class Pop(IR):
    pass


@dataclass
class Add(IR):
    pass


@dataclass
class Sub(IR):
    pass


@dataclass
class Mul(IR):
    pass


@dataclass
class Div(IR):
    pass


@dataclass
class Mod(IR):
    pass


@dataclass
class Eq(IR):
    pass


@dataclass
class Ne(IR):
    pass


@dataclass
class Lt(IR):
    pass


@dataclass
class Gt(IR):
    pass


@dataclass
class Le(IR):
    pass


@dataclass
class Ge(IR):
    pass


@dataclass
class And(IR):
    pass


@dataclass
class Or(IR):
    pass


@dataclass
class Not(IR):
    pass


@dataclass
class Jmp(IR):
    label: str


@dataclass
class Jmpf(IR):
    label: str


@dataclass
class Call(IR):
    name: str


@dataclass
class Ret(IR):
    pass


@dataclass
class Load(IR):
    name: str


@dataclass
class Store(IR):
    name: str


@dataclass
class Print(IR):
    pass


@dataclass
class Halt(IR):
    pass


@dataclass
class Label(IR):
    """Pseudo-instruction: marks a jump target. Not executed at runtime."""
    name: str
