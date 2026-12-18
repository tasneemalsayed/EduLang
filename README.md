# EduLang

### A Simple Programming Language for Beginners

EduLang is a beginner-friendly programming language implemented using Python. It demonstrates the main stages of programming language design and implementation.

## Features

- Variable declaration using `let`.
- Variable assignment.
- Arithmetic operations: `+`, `-`, `*`, `/`.
- Numeric and string data types.
- Print statements.
- If / Else conditional statements.
- While loops.
- Variable scope management.
- Lexical, syntax, semantic, and runtime error handling.
- Variable name suggestions for undeclared variables.
- Infinite loop protection.

## Project Architecture

| Component        | Description                                             |
| ---------------- | ------------------------------------------------------- |
| Lexer            | Converts source code into tokens.                       |
| Parser           | Checks syntax and builds an Abstract Syntax Tree (AST). |
| Symbol Table     | Manages variables and their scopes.                     |
| Semantic Checker | Checks declarations, data types, and semantic rules.    |
| Interpreter      | Executes EduLang programs.                              |
| Error Handler    | Reports errors with line numbers.                       |

## Technologies Used

- Python
- Git
- GitHub
- Visual Studio Code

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
│
├── examples/
│   ├── sum.edu
│   └── conditions.edu
│
├── tests/
│   ├── test_lexer.py
│   ├── test_parser.py
│   ├── test_semantic_checker.py
│   └── test_symbol_table.py
│
├── README.md
└── .gitignore
```

## How to Run

### 1. Run an Example

To execute the sum example:

```bash
python main.py examples/sum.edu
```

Expected output:

```text
15
```

To execute the conditions example:

```bash
python main.py examples/conditions.edu
```

Expected output:

```text
Adult
```

### 2. Run Tests

Run all project tests using:

```bash
python -m unittest discover -s tests -v
```

The project includes 24 automated tests covering the Lexer, Parser, Semantic Checker, and Symbol Table.

## Example Program

```text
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

EduLang supports four types of errors:

| Error Type     | Example                                 |
| -------------- | --------------------------------------- |
| Lexical Error  | Using an invalid character such as `@`. |
| Syntax Error   | Missing a semicolon `;`.                |
| Semantic Error | Using an undeclared variable.           |
| Runtime Error  | Division by zero.                       |

Errors include line numbers to help users identify problems.

## Project Goal

The goal of EduLang is to demonstrate how a simple programming language can be designed and implemented through lexical analysis, syntax analysis, semantic analysis, and interpretation.
