from errors import EduLangError


class Lexer:

    DIGITS = "0123456789"

    KEYWORDS = {
        "let": "LET",
        "if": "IF",
        "else": "ELSE",
        "while": "WHILE",
        "print": "PRINT"
    }

    TWO_CHAR_OPERATORS = {
        "==": "EQUAL_EQUAL",
        "!=": "NOT_EQUAL",
        ">=": "GREATER_EQUAL",
        "<=": "LESS_EQUAL"
    }

    ONE_CHAR_TOKENS = {
        "+": "PLUS",
        "-": "MINUS",
        "*": "MULTIPLY",
        "/": "DIVIDE",
        "=": "ASSIGN",
        ">": "GREATER",
        "<": "LESS",
        ";": "SEMICOLON",
        "(": "LEFT_PAREN",
        ")": "RIGHT_PAREN",
        "{": "LEFT_BRACE",
        "}": "RIGHT_BRACE"
    }

    def __init__(self, source_code):
        self.source_code = source_code
        self.position = 0
        self.line = 1
        self.tokens = []

    def tokenize(self):
     while self.position < len(self.source_code):
        char = self.source_code[self.position]

        if char.isspace():
            if char == "\n":
                self.line += 1
            self.position += 1

        elif char in self.DIGITS:
            self.read_number()

        elif char.isalpha() or char == "_":
            self.read_identifier()

        elif char == '"':
            self.read_string()

        elif (
             self.source_code[self.position:self.position + 2]
             in self.TWO_CHAR_OPERATORS
             or char in self.ONE_CHAR_TOKENS
      ):
             self.read_operator()

        else:
            raise EduLangError(
                "Lexical",
                self.line,
                f"unexpected character '{char}'."
            )

     self.tokens.append(("EOF", "", self.line))
     return self.tokens

    def read_number(self):

        start = self.position

        while (
            self.position < len(self.source_code)
            and self.source_code[self.position] in self.DIGITS
        ):
            self.position += 1

        if (
            self.position < len(self.source_code)
            and self.source_code[self.position] == "."
        ):
            self.position += 1

            if (
                self.position >= len(self.source_code)
                or not self.source_code[self.position] in self.DIGITS
            ):
              raise EduLangError(
                  "Lexical",
                 self.line,
                 "invalid number."
                )

            while (
                self.position < len(self.source_code)
                and self.source_code[self.position] in self.DIGITS
            ):
                self.position += 1

        value = self.source_code[start:self.position]

        if len(value) > 100:
            raise EduLangError("Lexical", self.line, "number is too long.")

        self.tokens.append(("NUMBER", value, self.line))

    def read_identifier(self):

        start = self.position

        while self.position < len(self.source_code):

            char = self.source_code[self.position]

            if char.isalnum() or char == "_":
                self.position += 1
            else:
                break

        value = self.source_code[start:self.position]

        token_type = self.KEYWORDS.get(value, "IDENTIFIER")

        self.tokens.append((token_type, value, self.line))

    def read_string(self):

        start_line = self.line
        self.position += 1
        start = self.position

        while (
            self.position < len(self.source_code)
            and self.source_code[self.position] != '"'
        ):
            if self.source_code[self.position] == "\n":
                self.line += 1

            self.position += 1

        if self.position >= len(self.source_code):
           raise EduLangError(
               "Lexical",
              start_line,
             "unterminated string."
            )

        value = self.source_code[start:self.position]

        self.position += 1

        self.tokens.append(("STRING", value, self.line))

    def read_operator(self):

        char = self.source_code[self.position]

        next_char = self.source_code[self.position + 1] \
            if self.position + 1 < len(self.source_code) else ""

        operator = char + next_char

        if operator in self.TWO_CHAR_OPERATORS:

            self.tokens.append((
                self.TWO_CHAR_OPERATORS[operator],
                operator,
                self.line
            ))

            self.position += 2

        else:

            self.tokens.append((
                self.ONE_CHAR_TOKENS[char],
                char,
                self.line
            ))

            self.position += 1