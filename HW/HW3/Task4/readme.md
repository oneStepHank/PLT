
# HW3 Task 4: Interpreter in Python

## 📦 Project Structure

```
HW3_Task4_[22100229]_[HanGyeolKim]/
├── main.py               # Main entry point (CLI handler)
├── README.md             # This file
└── code/
    ├── __init__.py       # Makes 'code' a Python package
    ├── ast.py            # AST definitions (Num, Add, With, IfExp, etc.)
    ├── parser.py         # S-expression parser
    ├── interpreter.py    # FAE interpreter (handles App, With, IfExp...)
    └── utils.py          # Helpers (lookup, num_operator, desugar, isRecursion)
```

## ⚙️ Dependencies

  * Python 3.10+

This project uses only the standard Python libraries (`sys`) and requires no external packages.

## 🚀 How to Run

The program is executed via the command line from the root directory of the project (`HW3_Task4_[...]/`).

### 1\. Running the Interpreter (Default)

To parse, desugar, and evaluate an expression, provide the code string as an argument.

**Usage:**
`python main.py "<code>"`

**Examples:**

```bash
# Non-recursive 'with' (desugared to App/Fun)
$ python main.py "{with {x 5} {+ x x}}"
NumV(10)

# Static Scope Test
$ python main.py "{with {x 10} {with {f {fun {y} {+ x y}}} {with {x 20} {f 5}}}}"
NumV(15)

# Recursive Factorial (Task 4 core test)
$ python main.py "{with {fac {fun {n} {if {= n 0} 1 {* n {fac {- n 1}}}}}} {fac 5}}"
NumV(120)

# Recursive Fibonacci (Task 4 'or'/'if' test)
$ python main.py "{with {fib {fun {n} {if {or {= n 0} {= n 1}} 1 {+ {fib {- n 1}} {fib {- n 2}}}}}} {fib 7}}"
NumV(21)
```

### 2\. Running the Parser Only (`-p` option)

To see the Abstract Syntax Tree (AST) output *before* the `desugar` pass, use the `-p` flag. This shows the original structure of the code as parsed.

**Usage:**
`python main.py -p "<code>"`

**Examples:**

```bash
# Basic Arithmetic
$ python main.py -p "{+ 10 5}"
Add(Num(10), Num(5))

# 'with' (shows 'With' object, *not* desugared to App/Fun)
$ python main.py -p "{with {x 3} {+ x x}}"
With(Id("x"), Num(3), Add(Id("x"), Id("x")))

# Recursive function (shows the original recursive 'With')
$ python main.py -p "{with {fac {fun {n} {if {= n 0} 1 {* n {fac {- n 1}}}}}} {fac 5}}"
With(Id("fac"), Fun(Id("n"), IfExp(Eq(Id("n"), Num(0)), Num(1), Mul(Id("n"), App(Id("fac"), Sub(Id("n"), Num(1)))))), App(Id("fac"), Num(5)))
```

### 3\. Running the Desugared AST (`-d` option)

To see the Abstract Syntax Tree (AST) output *after* the `desugar` pass, use the `-d` flag. This shows the original structure of the code as parsed.

**Usage:**
`python main.py -d "<code>"`

**Examples:**

```bash
# Basic Arithmetic
$ python main.py -d "{+ 10 5}"
App(Fun(Id("mk-rec"), Add(Num(10), Num(5))), Fun(Id("body-proc"), With(Id("fX"), Fun(Id("fY"), With(Id("f"), Fun(Id("x"), App(App(Id("fY"), Id("fY")), Id("x"))), App(Id("body-proc"), Id("f")))), App(Id("fX"), Id("fX")))))
```

## 📝 Language Definition (BNF)

The concrete syntax of RFAE (Recursive Functional Abstract Expression) is defined as follows:
```
<Expr> ::= <num>                                   ;; Integers (e.g., -1, 0, 1, 42)
         | <bool>                                  ;; Booleans (True, False, true, false)
         | <id>                                    ;; Identifiers (e.g., x, fac, n)
         | {+ <Expr> <Expr>}                       ;; Addition
         | {- <Expr> <Expr>}                       ;; Subtraction
         | {* <Expr> <Expr>}                       ;; Multiplication
         | {= <Expr> <Expr>}                       ;; Equality check (returns boolean)
         | {or <Expr> <Expr>}                      ;; Logical OR (short-circuiting)
         | {if <Expr> <Expr> <Expr>}               ;; Conditional Expression
         | {with {<id> <Expr>} <Expr>}             ;; Local binding (supports recursion via desugaring)
         | {fun {<id>} <Expr>}                     ;; Function definition (Lambda)
         | {<Expr> <Expr>}                         ;; Function application

<num>  ::= ... integer literals ...
<bool> ::= True | False | true | false
<id>   ::= ... variable names ...
```
---
SolveMySelf : N
- Assistance with refactoring match-case statements in Task 2 — Gemini
- Error handling: help with the __match_args__ section — Gemini
- Desugaring and desugaring-walker design ideas — ChatGPT
[Time] : 6 hrs