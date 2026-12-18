import unittest

from symbol_table import SymbolTable
from errors import EduLangError


class TestSymbolTable(unittest.TestCase):

    def setUp(self):
        self.table = SymbolTable()

    def test_declare_variable(self):
        self.table.declare("x", "number", 1)

        self.assertIsNotNone(self.table.lookup("x"))

    def test_duplicate_declaration(self):
        self.table.declare("x", "number", 1)

        with self.assertRaises(EduLangError):
            self.table.declare("x", "number", 2)

    def test_inner_scope(self):
        self.table.declare("x", "number", 1)

        self.table.enter_scope()
        self.table.declare("y", "number", 2)

        self.assertIsNotNone(self.table.lookup("x"))
        self.assertIsNotNone(self.table.lookup("y"))

    def test_variable_disappears_after_scope_exit(self):
        self.table.enter_scope()
        self.table.declare("y", "number", 2)

        self.table.exit_scope()

        self.assertIsNone(self.table.lookup("y"))

    def test_inner_variable_shadows_outer_variable(self):
        self.table.declare("x", "number", 1)

        self.table.enter_scope()
        self.table.declare("x", "string", 2)

        self.assertEqual(self.table.lookup("x")["type"], "string")

        self.table.exit_scope()

        self.assertEqual(self.table.lookup("x")["type"], "number")


if __name__ == "__main__":
    unittest.main()