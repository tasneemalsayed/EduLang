import unittest

from lexer import Lexer
from errors import EduLangError


class TestLexer(unittest.TestCase):

    def test_keywords(self):
        tokens = Lexer("let if else while print").tokenize()

        token_types = [token[0] for token in tokens[:-1]]

        self.assertEqual(
            token_types,
            ["LET", "IF", "ELSE", "WHILE", "PRINT"]
        )

    def test_number(self):
        tokens = Lexer("123 10.5").tokenize()

        self.assertEqual(tokens[0][1], "123")
        self.assertEqual(tokens[1][1], "10.5")

    def test_string(self):
        tokens = Lexer('"Hello"').tokenize()

        self.assertEqual(tokens[0][0], "STRING")
        self.assertEqual(tokens[0][1], "Hello")

    def test_operators(self):
        tokens = Lexer("== != >= <=").tokenize()

        token_types = [token[0] for token in tokens[:-1]]

        self.assertEqual(
            token_types,
            [
                "EQUAL_EQUAL",
                "NOT_EQUAL",
                "GREATER_EQUAL",
                "LESS_EQUAL"
            ]
        )

    def test_invalid_character(self):
        with self.assertRaises(EduLangError):
            Lexer("@").tokenize()


if __name__ == "__main__":
    unittest.main()