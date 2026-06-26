"""Lab 1: Lexer (Tokenizer) for MiniLang.

Converts source code text into a stream of Token objects.

YOU NEED TO IMPLEMENT:
    - next_token(): the main dispatch — look at current char, produce the right token
    - _read_ident():   read [a-zA-Z_][a-zA-Z0-9_]* and classify as keyword or identifier
    - _read_number():  read [0-9]+ and return an INTEGER token
"""

from tokens import Token, TokenType, KEYWORDS


class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.col = 1

    # ============================================================
    #  PROVIDED: helpers — you don't need to modify these
    # ============================================================

    @property
    def _current_char(self) -> str:
        """Return the current character, or '\\0' if at end."""
        if self.pos >= len(self.source):
            return '\0'
        return self.source[self.pos]

    @property
    def _is_at_end(self) -> bool:
        return self.pos >= len(self.source)

    def _advance(self) -> str:
        """Consume current char, return it, and advance position."""
        ch = self._current_char
        self.pos += 1
        if ch == '\n':
            self.line += 1
            self.col = 1
        else:
            self.col += 1
        return ch

    def _peek(self) -> str:
        """Look at the next character without consuming it."""
        if self.pos + 1 >= len(self.source):
            return '\0'
        return self.source[self.pos + 1]

    def _skip_whitespace(self):
        """Skip spaces, tabs, and newlines."""
        while self._current_char in (' ', '\t', '\n', '\r'):
            self._advance()

    # ============================================================
    #  TODO: implement next_token()
    # ============================================================

    def next_token(self) -> Token:
        """Read and return the next token from the source.

        Steps:
        1. Call self._skip_whitespace() to skip spaces/tabs/newlines.
        2. If at end (self._is_at_end), return an EOF token:
               return Token(TokenType.EOF, "", self.line, self.col)
        3. Check the current character (self._current_char):
           - If it's a letter or '_' → call self._read_ident()
           - If it's a digit → call self._read_number()
        4. Handle multi-character symbols by looking at self._peek():
           - '=' followed by '=' → advance twice, return EQ token
           - '!' followed by '=' → advance twice, return NE token
           - '<' followed by '=' → advance twice, return LE token
           - '>' followed by '=' → advance twice, return GE token
           - '&' followed by '&' → advance twice, return AND token
           - '|' followed by '|' → advance twice, return OR token
           - '-' followed by '>' → advance twice, return ARROW token
        5. Handle single-character symbols:
           + → PLUS, - → MINUS, * → STAR, / → SLASH, % → PERCENT
           ( → LPAREN, ) → RPAREN, { → LBRACE, } → RBRACE
           ; → SEMICOLON, : → COLON, , → COMMA
           < → LT, > → GT, = → ASSIGN, ! → NOT
        6. For any unrecognized character, raise:
               raise SyntaxError(f"Unexpected character: {ch}")
        """
        # TODO: YOUR CODE HERE (Lab 1)
        self._skip_whitespace()
        if self._is_at_end:
            return Token(TokenType.EOF, "", self.line, self.col)
        ch = self._current_char
        if 'a' <= ch <= 'z' or ch == '_':
            return self._read_ident()
        if ch.isdigit():
            return self._read_number()
        line,col = self.line, self.col
        match ch:
            case ':':
                self._advance()
                return Token(TokenType.COLON, ':', line, col)
            case ',':
                self._advance()
                return Token(TokenType.COMMA, ',', line, col)
            case ';':
                self._advance()
                return Token(TokenType.SEMICOLON, ';', line, col)
            case '(':
                self._advance()
                return Token(TokenType.LPAREN, '(', line, col)
            case ')':
                self._advance()
                return Token(TokenType.RPAREN, ')', line, col)
            case '{':
                self._advance()
                return Token(TokenType.LBRACE, '{', line, col)
            case '}':
                self._advance()
                return Token(TokenType.RBRACE, '}', line, col)
            case '+':
                self._advance()
                return Token(TokenType.PLUS, '+', line, col)
            case '*':
                self._advance()
                return Token(TokenType.STAR, '*', line, col)
            case '/':
                self._advance()
                return Token(TokenType.SLASH, '/', line, col)
            case '%':
                self._advance()
                return Token(TokenType.PERCENT, '%', line, col)
            case '=':
                if self._peek() == '=':
                    self._advance()
                    self._advance()
                    return Token(TokenType.EQ, '==', line, col)
                else:
                    self._advance()
                    return Token(TokenType.ASSIGN, '=', line, col)
            case '!':
                if self._peek() == '=':
                    self._advance()
                    self._advance()
                    return Token(TokenType.NE, '!=', line, col)
                else:
                    self._advance()
                    return Token(TokenType.NOT, '!', line, col)
            case '<':
                if self._peek() == '=':
                    self._advance()
                    self._advance()
                    return Token(TokenType.LE, '<=', line, col)
                else:
                    self._advance()
                    return Token(TokenType.LT, '<', line, col)
            case '>':
                if self._peek() == '=':
                    self._advance()
                    self._advance()
                    return Token(TokenType.GE, '>=', line, col)
                else:
                    self._advance()
                    return Token(TokenType.GT, '>', line, col)
            case '&':
                if self._peek() == '&':
                    self._advance()
                    self._advance()
                    return Token(TokenType.AND, '&&', line, col)
            case '|':
                if self._peek() == '|':
                    self._advance()
                    self._advance()
                    return Token(TokenType.OR, '||', line, col)
                else:
                    raise SyntaxError(f"Unexpected character: {ch}")
            case '-':
                if self._peek() == '>':
                    self._advance()
                    self._advance()
                    return Token(TokenType.ARROW, '->', line, col)
                else:
                    self._advance()
                    return Token(TokenType.MINUS, '-', line, col)
        
        raise SyntaxError(f"Unexpected character: {ch}")
        
    def _read_ident(self) -> Token:
        """Read an identifier or keyword.

        Called when current char is a letter (a-z, A-Z) or underscore (_).
        After this method returns, the lexer position should be right after
        the last character of the identifier.

        Steps:
        1. Record starting line and col.
        2. Accumulate characters while _current_char is alphanumeric or '_'.
        3. Check if the accumulated string is in the KEYWORDS dict
           (imported from tokens). If yes, the token type is KEYWORDS[text].
           Otherwise, the token type is TokenType.IDENT.
        4. Return a Token(type, text, start_line, start_col).

        Example:
            Input "fn"     → Token(FN, "fn", ...)
            Input "myVar"  → Token(IDENT, "myVar", ...)
        """
        # TODO: YOUR CODE HERE (Lab 1)
        token_str:str = ""
        line,col = self.line, self.col
        while self._current_char.isalnum() or self._current_char == '_':
              token_str += self._advance()
        if token_str in KEYWORDS:
            return Token(KEYWORDS[token_str], token_str, line, col)
        else:
            return Token(TokenType.IDENT, token_str, line, col)

    # ============================================================
    #  TODO: implement _read_number()
    # ============================================================

    def _read_number(self) -> Token:
        """Read an integer literal.

        Called when current char is a digit (0-9).
        After this method returns, the lexer position should be right after
        the last digit.

        Steps:
        1. Record starting line and col.
        2. Accumulate digits while _current_char isdigit().
        3. Return Token(INTEGER, text, start_line, start_col).

        Example:
            Input "42" → Token(INTEGER, "42", ...)
        """
        # TODO: YOUR CODE HERE (Lab 1)
        token_str:str = ""
        line,col = self.line, self.col
        while self._current_char.isdigit():
              token_str += self._advance()
        return Token(TokenType.INTEGER, token_str, line, col)

    # ============================================================
    #  PROVIDED: tokenize() — you don't need to modify this
    # ============================================================

    def tokenize(self) -> list[Token]:
        """Return the complete list of tokens from the source."""
        tokens = []
        while True:
            token = self.next_token()
            tokens.append(token)
            if token.type == TokenType.EOF:
                break
        return tokens
