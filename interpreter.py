from errors import EduLangError


class Interpreter:

    def __init__(self):
        self.scopes = [{}]

    # Enter a new scope
    def enter_scope(self):
        self.scopes.append({})

    # Exit current scope
    def exit_scope(self):
        if len(self.scopes) > 1:
            self.scopes.pop()

    # Format values for display
    def format_value(self, value):
        if isinstance(value, float):
            value = round(value, 10)

            if value == int(value):
                return str(int(value))

        return str(value)

    # Stop numbers that are too large to work with
    def check_size(self, value, line):
        if isinstance(value, (int, float)) and abs(value) > 1e100:
            raise EduLangError("Runtime", line, "number is too large.")

        return value

    # Find variable
    def lookup(self, name, line):
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]

        raise EduLangError(
            "Runtime",
            line,
            f"variable '{name}' is not defined."
        )

    # Execute all statements
    def execute(self, statements):
        for statement in statements:
            self.execute_statement(statement)

    # Execute a statement
    def execute_statement(self, statement):

        statement_type = statement["type"]

        # Variable declaration
        if statement_type == "declaration":
            name = statement["name"]
            value = self.evaluate(statement["value"])

            self.scopes[-1][name] = value

        # Variable assignment
        elif statement_type == "assignment":
            name = statement["name"]
            line = statement["line"]
            value = self.evaluate(statement["value"])

            for scope in reversed(self.scopes):
                if name in scope:
                    scope[name] = value
                    return

            raise EduLangError(
                "Runtime",
                line,
                f"variable '{name}' is not defined."
            )

        # Print
        elif statement_type == "print":
            value = self.evaluate(statement["value"])
            print(self.format_value(value))

        # If statement
        elif statement_type == "if":
            condition = self.evaluate(statement["condition"])

            if condition:
                self.enter_scope()

                try:
                    self.execute(statement["then_branch"])
                finally:
                    self.exit_scope()

            elif statement["else_branch"]:
                self.enter_scope()

                try:
                    self.execute(statement["else_branch"])
                finally:
                    self.exit_scope()

        # While statement
        elif statement_type == "while":
            count = 0

            while self.evaluate(statement["condition"]):
                count += 1

                if count > 100000:
                    raise EduLangError(
                        "Runtime",
                        statement["condition"].get("line", 1),
                        "loop ran more than 100000 times (infinite loop?)."
                    )

                self.enter_scope()

                try:
                    self.execute(statement["body"])
                finally:
                    self.exit_scope()

    # Evaluate expressions
    def evaluate(self, expression):

        expression_type = expression["type"]

        # Number
        if expression_type == "number":
            return expression["value"]

        # String
        elif expression_type == "string":
            return expression["value"]

        # Variable
        elif expression_type == "variable":
            return self.lookup(
                expression["name"],
                expression["line"]
            )

        # Unary expression
        elif expression_type == "unary":
            value = self.evaluate(expression["value"])

            if expression["operator"] == "-":
                return -value

        # Binary expression
        elif expression_type == "binary":

            left = self.evaluate(expression["left"])
            right = self.evaluate(expression["right"])

            operator = expression["operator"]

            try:
                if operator == "+":
                    return self.check_size(left + right, expression["line"])

                elif operator == "-":
                    return self.check_size(left - right, expression["line"])

                elif operator == "*":
                    return self.check_size(left * right, expression["line"])

                elif operator == "/":
                    if right == 0:
                        raise EduLangError(
                            "Runtime",
                            expression["line"],
                            "division by zero."
                        )

                    return self.check_size(left / right, expression["line"])

                elif operator == ">":
                    return left > right

                elif operator == "<":
                    return left < right

                elif operator == ">=":
                    return left >= right

                elif operator == "<=":
                    return left <= right

                elif operator == "==":
                    return left == right

                elif operator == "!=":
                    return left != right

            except EduLangError:
                raise

            except TypeError:
                raise EduLangError(
                    "Runtime",
                    expression["line"],
                    "invalid operation between values."
                )

        raise EduLangError(
            "Runtime",
            expression.get("line", 1),
            "unknown expression."
        )