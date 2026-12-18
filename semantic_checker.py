import difflib

from symbol_table import SymbolTable
from errors import EduLangError

class SemanticChecker:

    def __init__(self):
        self.symbol_table = SymbolTable()

    # Check all statements
    def check(self, statements):
        for statement in statements:
            self.check_statement(statement)

    # Prevent boolean values from being stored or printed
    def require_value(self, data_type, line, where):
        if data_type == "boolean":
            raise EduLangError(
                "Semantic",
                line,
                f"a comparison can only be used as a condition, not {where}."
            )

    # Check statements
    def check_statement(self, statement):

        statement_type = statement["type"]

        # Variable declaration
        if statement_type == "declaration":
            name = statement["name"]
            line = statement["line"]

            data_type = self.check_expression(statement["value"])

            self.require_value(
                data_type,
                line,
                "stored in a variable"
            )

            self.symbol_table.declare(name, data_type, line)

        # Variable assignment
        elif statement_type == "assignment":
            name = statement["name"]
            line = statement["line"]

            info = self.symbol_table.lookup(name)

            if info is None:
                self.raise_undeclared(name, line)

            data_type = self.check_expression(statement["value"])

            self.require_value(
                data_type,
                line,
                "stored in a variable"
            )

            if info["type"] != data_type:
                raise EduLangError(
                    "Semantic",
                    line,
                    f"cannot assign {data_type} to variable '{name}' "
                    f"of type {info['type']}."
                )

        # Print statement
        elif statement_type == "print":
            value = statement["value"]
            data_type = self.check_expression(value)

            self.require_value(
                data_type,
                value.get("line", 1),
                "printed"
            )

        # If statement
        elif statement_type == "if":
            condition = statement["condition"]
            condition_type = self.check_expression(condition)

            if condition_type != "boolean":
                raise EduLangError(
                    "Semantic",
                    condition.get("line", 1),
                    "if condition must be boolean."
                )

            self.symbol_table.enter_scope()

            try:
                self.check(statement["then_branch"])
            finally:
                self.symbol_table.exit_scope()

            if statement["else_branch"]:
                self.symbol_table.enter_scope()

                try:
                    self.check(statement["else_branch"])
                finally:
                    self.symbol_table.exit_scope()

        # While statement
        elif statement_type == "while":
            condition = statement["condition"]
            condition_type = self.check_expression(condition)

            if condition_type != "boolean":
                raise EduLangError(
                    "Semantic",
                    condition.get("line", 1),
                    "while condition must be boolean."
                )

            self.symbol_table.enter_scope()

            try:
                self.check(statement["body"])
            finally:
                self.symbol_table.exit_scope()

    # Check expressions
    def check_expression(self, expression):

        expression_type = expression["type"]

        # Number
        if expression_type == "number":
            return "number"

        # String
        elif expression_type == "string":
            return "string"

        # Variable
        elif expression_type == "variable":
            name = expression["name"]
            line = expression["line"]

            info = self.symbol_table.lookup(name)

            if info is None:
                self.raise_undeclared(name, line)

            return info["type"]

        # Unary expression
        elif expression_type == "unary":
            value_type = self.check_expression(expression["value"])

            if value_type != "number":
                raise EduLangError(
                    "Semantic",
                    expression["line"],
                    "unary minus requires a number."
                )

            return "number"

        # Binary expression
        elif expression_type == "binary":
            left_type = self.check_expression(expression["left"])
            right_type = self.check_expression(expression["right"])

            operator = expression["operator"]
            line = expression["line"]

            # Arithmetic operators
            if operator in ["+", "-", "*", "/"]:

                if left_type != "number" or right_type != "number":
                    raise EduLangError(
                        "Semantic",
                        line,
                        "arithmetic operators require numbers."
                    )

                return "number"

            # Comparison operators
            elif operator in [">", "<", ">=", "<="]:

                if left_type != "number" or right_type != "number":
                    raise EduLangError(
                        "Semantic",
                        line,
                        "comparison operators require numbers."
                    )

                return "boolean"

            # Equality operators
            elif operator in ["==", "!="]:

                if left_type == "boolean" or right_type == "boolean":
                    raise EduLangError(
                        "Semantic",
                        line,
                        "a comparison cannot be compared again."
                    )

                if left_type != right_type:
                    raise EduLangError(
                        "Semantic",
                        line,
                        "cannot compare different data types."
                    )

                return "boolean"

        raise EduLangError(
            "Semantic",
            expression.get("line", 1),
            "unknown expression."
        )

    # Handle undeclared variables and suggest similar names
    def raise_undeclared(self, name, line):

        message = (
            f"variable '{name}' is not declared in this scope."
        )

        close = difflib.get_close_matches(
            name,
            self.symbol_table.visible_names(),
            n=1
        )

        if close:
            message += f" Did you mean '{close[0]}'?"

        raise EduLangError(
            "Semantic",
            line,
            message
        )