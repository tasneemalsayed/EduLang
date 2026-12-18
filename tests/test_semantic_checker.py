import unittest

from lexer import Lexer
from parser import Parser
from semantic_checker import SemanticChecker
from errors import EduLangError


class TestSemanticChecker(unittest.TestCase):

    def check_code(self, code):
        tokens = Lexer(code).tokenize()
        tree = Parser(tokens).parse_program()
        SemanticChecker().check(tree)

    def test_valid_declaration(self):
        self.check_code("let x = 10; print(x);")

    def test_undeclared_variable(self):
        with self.assertRaises(EduLangError):
            self.check_code("print(x);")

    def test_duplicate_declaration(self):
        with self.assertRaises(EduLangError):
            self.check_code("let x = 10; let x = 20;")

    def test_comparison_in_declaration(self):
        with self.assertRaises(EduLangError):
            self.check_code("let x = 1 < 2;")

    def test_invalid_arithmetic(self):
        with self.assertRaises(EduLangError):
            self.check_code('let x = "hello" + 5;')

    def test_valid_if_condition(self):
        self.check_code("if (1 < 2) { let x = 5; }")

    def test_variable_outside_scope(self):
        with self.assertRaises(EduLangError):
            self.check_code(
                "if (1 < 2) { let x = 5; } print(x);"
            )

    def test_nested_comparisons(self):
        with self.assertRaises(EduLangError):
            self.check_code("print((1 < 2) == (3 < 4));")


if __name__ == "__main__":
    unittest.main()