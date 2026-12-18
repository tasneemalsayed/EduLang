# EduLang

### A Simple Programming Language for Beginners

EduLang is a simple beginner-friendly programming language implemented using Python.

The project demonstrates the main stages of programming language design and implementation.

## Features

- Variable declaration using `let`.
- Variable assignment.
- Arithmetic operations.
- Numeric and string data types.
- Print statements.
- If / Else conditional statements.
- While loops.
- Variable scope management.
- Lexical, syntax, semantic, and runtime error handling.
- Variable name suggestions for undeclared variables.
- Infinite loop protection.

## Project Architecture

The language consists of the following components:

1. **Lexer:** Converts source code into tokens.
2. **Parser:** Checks syntax and builds an Abstract Syntax Tree (AST).
3. **Symbol Table:** Manages variables and their scopes.
4. **Semantic Checker:** Checks variable declarations, data types, and semantic rules.
5. **Interpreter:** Executes the program.
6. **Error Handler:** Provides clear error messages with line numbers.

## Technologies Used

- Python
- Visual Studio Code
- Git
- GitHub

## Project Structure

```text
EduLang/
│
├── main.py
├── lexer.py
├── parser.py
├── symbol_table.py
├── semantic_checker.py
├── interpreter.py
├── errors.py
├── tests/
├── examples/
├── .gitignore
└── README.md
```

## How to Run

1. Make sure Python is installed.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

## Example

```python
let sum = 0;
let i = 1;

while (i <= 5) {
    sum = sum + i;
    i = i + 1;
}

print(sum);
```

Output:

```text
15
```

## Error Handling

EduLang provides clear error messages for:

- Lexical errors.
- Syntax errors.
- Semantic errors.
- Runtime errors.

## Project Goal

The goal of EduLang is to demonstrate how a simple programming language is designed and implemented through different compiler and interpreter stages.