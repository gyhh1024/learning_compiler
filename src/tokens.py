"""Token types and Token dataclass for MiniLang lexer."""

from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    # Keywords
    FN = auto()
    INT_TYPE = auto()
    BOOL_TYPE = auto()
    IF = auto()
    ELSE = auto()
    WHILE = auto()
    RETURN = auto()
    PRINT = auto()
    TRUE = auto()
    FALSE = auto()

    # Literals
    IDENT = auto()
    INTEGER = auto()

    # Symbols
    PLUS = auto()        # +
    MINUS = auto()       # -
    STAR = auto()        # *
    SLASH = auto()       # /
    PERCENT = auto()     # %
    ASSIGN = auto()      # =
    LPAREN = auto()      # (
    RPAREN = auto()      # )
    LBRACE = auto()      # {
    RBRACE = auto()      # }
    SEMICOLON = auto()   # ;
    COLON = auto()       # :
    ARROW = auto()       # ->
    COMMA = auto()       # ,
    EQ = auto()          # ==
    NE = auto()          # !=
    LT = auto()          # <
    GT = auto()          # >
    LE = auto()          # <=
    GE = auto()          # >=
    AND = auto()         # &&
    OR = auto()          # ||
    NOT = auto()         # !

    EOF = auto()


KEYWORDS = {
    "fn": TokenType.FN,
    "int": TokenType.INT_TYPE,
    "bool": TokenType.BOOL_TYPE,
    "if": TokenType.IF,
    "else": TokenType.ELSE,
    "while": TokenType.WHILE,
    "return": TokenType.RETURN,
    "print": TokenType.PRINT,
    "true": TokenType.TRUE,
    "false": TokenType.FALSE,
}


@dataclass
class Token:
    type: TokenType
    lexeme: str
    line: int
    col: int

    def __repr__(self):
        return f"Token({self.type.name}, '{self.lexeme}', line={self.line}, col={self.col})"
