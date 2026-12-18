import unittest

from lexer import Lexer
from parser import Parser
from errors import EduLangError


class TestParser(unittest.TestCase):

    def parse(self, code):
        tokens = Lexer(code).tokenize()
        return Parser(tokens).parse_program()

    def test_declaration(self):
        tree = self.parse("let x = 10;")

        self.assertEqual(tree[0]["type"], "declaration")
        self.assertEqual(tree[0]["name"], "x")

    def test_assignment(self):
        tree = self.parse("x = 20;")

        self.assertEqual(tree[0]["type"], "assignment")

    def test_print(self):
        tree = self.parse("print(10);")

        self.assertEqual(tree[0]["type"], "print")

    def test_if_statement(self):
        tree = self.parse("if (1 < 2) { print(1); }")

        self.assertEqual(tree[0]["type"], "if")

    def test_while_statement(self):
        tree = self.parse("while (1 < 2) { print(1); }")

        self.assertEqual(tree[0]["type"], "while")

    def test_missing_semicolon(self):
        with self.assertRaises(EduLangError):
            self.parse("let x = 10")


if __name__ == "__main__":
    unittest.main()