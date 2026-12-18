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


if __name__ == "__main__":

 code = """
while (1 < 2) {
    print(1);
}
"""

run(code)