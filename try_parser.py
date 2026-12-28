import json
from lexer import Lexer
from parser import Parser
from errors import EduLangError

code = """let x = 10
print(x);"""

try:
    tokens = Lexer(code).tokenize()
    tree = Parser(tokens).parse_program()
    print("ACCEPTED. Syntax tree:")
    print(json.dumps(tree, indent=2))
except EduLangError as error:
    print("REJECTED:", error)