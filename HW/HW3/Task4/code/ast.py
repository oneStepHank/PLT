"""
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
"""
class ExprValue:
    pass

class NumV(ExprValue):
    __match_args__ = ('n',)
    """NumV"""
    def __init__(self, n):
        self.n = n
    def __repr__(self):
        return f"NumV({self.n})"

class BoolV(ExprValue):
    __match_args__ = ('v',)
    """Represents an evaluated boolean value (True/False)."""
    def __init__(self, v: bool):
        self.v = v
    def __repr__(self):
        return f"BoolV({self.v})"

class ClosureV(ExprValue):
    """Represents an evaluated function value (closure)."""
    __match_args__ = ('param', 'body', 'ds')
    def __init__(self, param, body, ds):
        self.param = param
        self.body = body
        self.ds = ds
    def __repr__(self):
        return f"ClosureV({self.param}, {self.body}, <env>)"

################################################################################
# 2. Deferred Substitution Environment (DefrdSub)
# Environment mapping identifiers to values
################################################################################

class DefrdSub:
    """Base class for deferred substitution environments."""
    pass

class MtSub(DefrdSub):
    """Empty substitution/environment."""
    def __init__(self):
        pass
    def __repr__(self):
        return "MtSub()"

class ASub(DefrdSub):
    """Environment with an added binding (name, value)."""
    def __init__(self, name, value, saved_ds):
        self.name = name
        self.value = value
        self.saved_ds = saved_ds
    def __repr__(self):
        return f"ASub({self.name}, {self.value}, {self.saved_ds})"

################################################################################
# 3. Abstract Syntax Tree (AST) Expressions (Expr)
# Expressions produced by the parser
################################################################################

class Expr:
    """Base class for all AST expressions."""
    pass

class ArithmeticExpr(Expr):
    __match_args__ = ('lhs', 'rhs')
    pass
class CompareExpr(Expr):
    __match_args__ = ('lhs', 'rhs')
    pass 

class Num(Expr):
    """Numeric literal (e.g., 5)."""
    __match_args__ = ('n',)
    def __init__(self, n):
        self.n = n
    def __repr__(self):
        return f"Num({self.n})"
class BoolE(Expr):
    """Boolean literal (e.g., True, False)."""
    __match_args__ = ('v',)
    def __init__(self, v):
        self.n = v
    def __repr__(self):
        return f"Num({self.v})"

class Add(ArithmeticExpr):
    """Addition (e.g., {+ lhs rhs})."""
    def __init__(self, lhs, rhs):
        self.lhs = lhs
        self.rhs = rhs
    def __repr__(self):
        return f"Add({self.lhs}, {self.rhs})"

class Sub(ArithmeticExpr):
    """Subtraction (e.g., {- lhs rhs})."""
    def __init__(self, lhs, rhs):
        self.lhs = lhs
        self.rhs = rhs
    def __repr__(self):
        return f"Sub({self.lhs}, {self.rhs})"

class Mul(ArithmeticExpr):
    """Multiple (e.g., {* lhs rhs})."""
    def __init__(self, lhs, rhs):
        self.lhs = lhs
        self.rhs = rhs
    def __repr__(self):
        return f"Mul({self.lhs}, {self.rhs})"
    
class Id(Expr):
    """Identifier (variable name) (e.g., x)."""
    def __init__(self, name):
        self.name = name
    def __repr__(self):
        return f"Id(\"{self.name}\")"

class Fun(Expr):
    """Function definition (e.g., {fun {param} body})."""
    __match_args__ = ('param','body')
    def __init__(self, param, body):
        self.param = param
        self.body = body
    def __repr__(self):
        return f"Fun({self.param}, {self.body})"

class App(Expr):
    """Function application (e.g., {ftn arg})."""
    __match_args__ = ('ftn','arg')
    def __init__(self, ftn, arg):
        self.ftn = ftn
        self.arg = arg
    def __repr__(self):
        return f"App({self.ftn}, {self.arg})"

class With(Expr):
    """
    'with' expression.
    It is not immediately desugared into
    App(Fun(...)). The desugar function inspects With to determine recursion.
    (e.g., {with {name value} body})
    """
    __match_args__ = ('name','value','body')
    def __init__(self, name, value, body):
        self.name = name
        self.value = value
        self.body = body
    def __repr__(self):
        return f"With({self.name}, {self.value}, {self.body})"

class Eq(CompareExpr):
    """Equality comparison operator (e.g., {= lhs rhs})."""
    def __init__(self, lhs, rhs):
        self.lhs = lhs
        self.rhs = rhs
    def __repr__(self):
        return f"Eq({self.lhs}, {self.rhs})"

class OrOp(CompareExpr):
    """Logical 'or' operator (e.g., {or lhs rhs})."""
    def __init__(self, lhs, rhs):
        self.lhs = lhs
        self.rhs = rhs
    def __repr__(self):
        return f"OrOp({self.lhs}, {self.rhs})"

class IfExp(Expr):
    """If expression (e.g., {if test then else})."""
    __match_args__ = ('test','then_e','else_e')
    def __init__(self, test, then_e, else_e):
        self.test = test
        self.then_e = then_e
        self.else_e = else_e
    def __repr__(self):
        return f"IfExp({self.test}, {self.then_e}, {self.else_e})"
