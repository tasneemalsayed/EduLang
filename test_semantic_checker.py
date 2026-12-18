from lexer import Lexer
from parser import Parser
from semantic_checker import SemanticChecker
from errors import EduLangError


def run_test(name, code, should_pass):

    print(f"\n--- {name} ---")

    try:
        tokens = Lexer(code).tokenize()
        tree = Parser(tokens).parse_program()

        checker = SemanticChecker()
        checker.check(tree)

        if should_pass:
            print("PASS: Code accepted correctly.")
        else:
            print("FAIL: Expected a semantic error, but code was accepted.")

    except EduLangError as error:

        if should_pass:
            print("FAIL:", error)
        else:
            print("PASS: Error detected correctly.")
            print(error)

    except Exception as error:
        print("UNEXPECTED ERROR:", error)


# Test 1: Valid declaration
run_test(
    "Valid declaration",
    "let x = 10; print(x);",
    True
)

# Test 2: Undeclared variable
run_test(
    "Undeclared variable",
    "print(x);",
    False
)

# Test 3: Duplicate variable in same scope
run_test(
    "Duplicate declaration",
    "let x = 10; let x = 20;",
    False
)

# Test 4: Comparison stored in variable
run_test(
    "Comparison in declaration",
    "let x = 1 < 2;",
    False
)

# Test 5: Arithmetic with different data types
run_test(
    "Invalid arithmetic",
    'let x = "hello" + 5;',
    False
)

# Test 6: Valid if condition
run_test(
    "Valid if condition",
    "if (1 < 2) { let x = 5; }",
    True
)

# Test 7: Variable outside its scope
run_test(
    "Variable outside scope",
    "if (1 < 2) { let x = 5; } print(x);",
    False
)

# Test 8: Comparing two comparison results
run_test(
    "Nested comparisons",
    "print((1 < 2) == (3 < 4));",
    False
)