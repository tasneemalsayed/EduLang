from lexer import Lexer

for t in Lexer("let total = 12.5 + x;").tokenize():
    print(t)