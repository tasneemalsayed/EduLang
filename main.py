import sys

from lexer import Lexer
from parser import Parser
from semantic_checker import SemanticChecker
from interpreter import Interpreter
from errors import EduLangError


def run(code):
    try:
        # Stage 1: Lexical Analysis
        tokens = Lexer(code).tokenize()

        # Stage 2: Syntax Analysis
        tree = Parser(tokens).parse_program()

        # Stage 3: Semantic Analysis
        SemanticChecker().check(tree)

        # Stage 4: Execution
        Interpreter().execute(tree)

    except EduLangError as error:
        print(error)

    except RecursionError:
        print("Syntax error: the program is nested too deeply.")


def main():

    if len(sys.argv) > 1:
        file_path = sys.argv[1]

        try:
            with open(file_path, "r", encoding="utf-8-sig") as file:
                code = file.read()

            run(code)

        except FileNotFoundError:
            print(f"Error: File '{file_path}' not found.")

        except UnicodeDecodeError:
            print(f"Error: File '{file_path}' is not UTF-8 text.")

        except OSError as error:
            print(f"Error reading file: {error}")

    else:
        print("EduLang - Simple Programming Language")
        print("Usage: python main.py <file.edu>")


if __name__ == "__main__":
    main()