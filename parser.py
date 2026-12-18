from errors import EduLangError

class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    # Get current token
    def current(self):
        return self.tokens[self.position]

    # Move to next token
    def advance(self):
        token = self.current()

        if token[0] != "EOF":
            self.position += 1

        return token

    # Check and consume token
    def match(self, *types):

        if self.current()[0] in types:
            return self.advance()

        return None

    # Require a specific token
    def consume(self, token_type, message):

        if self.current()[0] == token_type:
            return self.advance()

        # Fix line number when semicolon is missing
        if token_type == "SEMICOLON" and self.position > 0:
            line = self.tokens[self.position - 1][2]
        else:
            line = self.current()[2]

        raise EduLangError(
            "Syntax",
             line,
            message.lower() + "."
            )

    # Parse complete program
    def parse_program(self):

        statements = []

        while self.current()[0] != "EOF":
            statements.append(self.parse_statement())

        return statements

    # Parse statements
    def parse_statement(self):

        if self.match("LET"):
            return self.parse_declaration()

        if self.match("PRINT"):
            return self.parse_print()

        if self.match("IF"):
            return self.parse_if()

        if self.match("WHILE"):
            return self.parse_while()

        if (
            self.current()[0] == "IDENTIFIER"
            and self.position + 1 < len(self.tokens)
            and self.tokens[self.position + 1][0] == "ASSIGN"
        ):
            return self.parse_assignment()

        raise EduLangError(
             "Syntax",
             self.current()[2],
             "invalid statement."
         )

    # Variable declaration
    def parse_declaration(self):

        name = self.consume(
            "IDENTIFIER",
            "Expected variable name"
        )

        self.consume("ASSIGN", "Expected '='")

        value = self.parse_expression()

        self.consume("SEMICOLON", "Expected ';'")

        return {
            "type": "declaration",
            "name": name[1],
            "value": value,
            "line": name[2]
        }

    # Variable assignment
    def parse_assignment(self):

        name = self.consume(
            "IDENTIFIER",
            "Expected variable name"
        )

        self.consume("ASSIGN", "Expected '='")

        value = self.parse_expression()

        self.consume("SEMICOLON", "Expected ';'")

        return {
            "type": "assignment",
            "name": name[1],
            "value": value,
            "line": name[2]
        }

    # Print statement
    def parse_print(self):

        self.consume("LEFT_PAREN", "Expected '('")

        value = self.parse_expression()

        self.consume("RIGHT_PAREN", "Expected ')'")

        self.consume("SEMICOLON", "Expected ';'")

        return {
            "type": "print",
            "value": value
        }

    # If / Else statement
    def parse_if(self):

        self.consume("LEFT_PAREN", "Expected '('")

        condition = self.parse_expression()

        self.consume("RIGHT_PAREN", "Expected ')'")

        then_branch = self.parse_block()

        else_branch = []

        if self.match("ELSE"):
            else_branch = self.parse_block()

        return {
            "type": "if",
            "condition": condition,
            "then_branch": then_branch,
            "else_branch": else_branch
        }

    # While loop
    def parse_while(self):

        self.consume("LEFT_PAREN", "Expected '('")

        condition = self.parse_expression()

        self.consume("RIGHT_PAREN", "Expected ')'")

        body = self.parse_block()

        return {
            "type": "while",
            "condition": condition,
            "body": body
        }

    # Parse block { }
    def parse_block(self):

        self.consume("LEFT_BRACE", "Expected '{'")

        statements = []

        while (
            self.current()[0] != "RIGHT_BRACE"
            and self.current()[0] != "EOF"
        ):
            statements.append(self.parse_statement())

        self.consume("RIGHT_BRACE", "Expected '}'")

        return statements

    # Expressions
    def parse_expression(self):
        return self.parse_equality()

    # Equality operators: == !=
    def parse_equality(self):

        left = self.parse_comparison()

        while (operator := self.match(
            "EQUAL_EQUAL",
            "NOT_EQUAL"
        )):

            right = self.parse_comparison()

            left = {
                "type": "binary",
                "left": left,
                "operator": operator[1],
                "right": right,
                "line": operator[2]
            }

        return left

    # Comparison operators: > < >= <=
    def parse_comparison(self):

        left = self.parse_addition()

        while (operator := self.match(
            "GREATER",
            "LESS",
            "GREATER_EQUAL",
            "LESS_EQUAL"
        )):

            right = self.parse_addition()

            left = {
                "type": "binary",
                "left": left,
                "operator": operator[1],
                "right": right,
                "line": operator[2]
            }

        return left

    # Addition and subtraction
    def parse_addition(self):

        left = self.parse_multiplication()

        while (operator := self.match(
            "PLUS",
            "MINUS"
        )):

            right = self.parse_multiplication()

            left = {
                "type": "binary",
                "left": left,
                "operator": operator[1],
                "right": right,
                "line": operator[2]
            }

        return left

    # Multiplication and division
    def parse_multiplication(self):

        left = self.parse_unary()

        while (operator := self.match(
            "MULTIPLY",
            "DIVIDE"
        )):

            right = self.parse_unary()

            left = {
                "type": "binary",
                "left": left,
                "operator": operator[1],
                "right": right,
                "line": operator[2]
            }

        return left

    # Unary minus
    def parse_unary(self):

        if (operator := self.match("MINUS")):

            return {
                "type": "unary",
                "operator": "-",
                "value": self.parse_unary(),
                "line": operator[2]
            }

        return self.parse_primary()

    # Primary expressions
    def parse_primary(self):

        token = self.current()

        # Number
        if self.match("NUMBER"):

            value = (
                int(token[1])
                if "." not in token[1]
                else float(token[1])
            )

            return {
                "type": "number",
                "value": value,
                "line": token[2]
            }

        # String
        if self.match("STRING"):

            return {
                "type": "string",
                "value": token[1],
                "line": token[2]
            }

        # Variable
        if self.match("IDENTIFIER"):

            return {
                "type": "variable",
                "name": token[1],
                "line": token[2]
            }

        # Parentheses
        if self.match("LEFT_PAREN"):

            expression = self.parse_expression()

            self.consume("RIGHT_PAREN", "Expected ')'")

            return expression

        raise EduLangError(
            "Syntax",
            token[2],
          "expected a value or expression."
        )