
# HW3 Task 4: RFAE Interpreter in Python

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

  * Python 3.x

This project uses only the standard Python libraries (`sys`) and requires no external packages.

## 🚀 How to Run

The program is executed via the command line from the root directory of the project (`HW3_Task4_[...]/`).

### 1\. Running the Interpreter (Default)

To parse, desugar, and evaluate an RFAE expression, provide the code string as an argument.

**Usage:**
`python main.py "<RFAE_code>"`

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

To see the Abstract Syntax Tree (AST) output *before* the `desugar` pass, use the `-p` flag. This shows the original structure of the RFAE code as parsed.

**Usage:**
`python main.py -p "<RFAE_code>"`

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