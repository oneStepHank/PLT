## 📦 Structure
```
HW3_Task2_[22100229]_[HanGyeolKim]/
└── main.py               # Main entry point (CLI handler)
└── README.md             # This file
└── code/  
    └── __init__.py       # Makes 'code' a Python package  
    └── ast.py            # Abstract Syntax Tree class definitions  
    └── parser.py         # S-expression parser and desugaring logic  
    └── interpreter.py    # FAE interpreter (interp, lookup)  
    └── uitls.py    # lookup, num_operator
```

## ⚙️ Dependencies

  * Python 3.x


## 🚀 How to Run

The program is executed via the command line from the root directory of the project (`HW3_Task2_[22100229]_[HanGyeolKim]/`).

### 1\. Running the Interpreter (Default)

To parse and evaluate an FAE expression, provide the code string as an argument.

**Usage:**
`python main.py "<FAE>"`

**Examples:**

```
# Basic Arithmetic
$ python main.py "{+ 10 5}"
NumV(15)

# 'with'
$ python main.py "{with {x 3} {+ x x}}"
NumV(6)

# Function application (static scope test)
$ python main.py "{with {x 3} {with {f {fun {y} {+ x y}}} {with {x 5} {f 4}}}}"
NumV(7)
```

### 2\. Running the Parser Only (`-p` option)

To see the Abstract Syntax Tree (AST) output *after* desugaring, use the `-p` flag before the code string.  
This demonstrates how `with` is converted to `App(Fun(...), ...)` .

**Usage:**
`python main.py -p "<FAE>"`

**Examples:**

```
# Basic Arithmetic
$ python main.py -p "{+ 10 5}"
Add(Num(10), Num(5))

# 'with' desugaring
$ python main.py -p "{with {x 3} {+ x x}}"
App(Fun(Id("x"), Add(Id("x"), Id("x"))), Num(3))

# Function application
$ python main.py -p "{{fun {x} {+ x 10}} 3}"
App(Fun(Id("x"), Add(Id("x"), Num(10))), Num(3))
```