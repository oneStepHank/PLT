""" ExprValue """
class ExprValue:
    pass

class NumV(ExprValue):
    def __init__(self,n):
        self.n = n
    def __repr__(self):
        return f"NumV({self.n})"
    
class ClosureV(ExprValue):
    def __init__(self,param, body, ds):
        self.param = param
        self.body = body
        self.ds = ds

""" Expr """
class Expr:
    pass

class Num(Expr):
    def __init__(self, n):
        self.n = n

    def __repr__(self):
        return f"Num({self.n})"

class Add(Expr):
    def __init__(self, lhs, rhs):
        self.lhs = lhs
        self.rhs = rhs

    def __repr__(self):
        return f"Add({self.lhs}, {self.rhs})"

class Sub(Expr):
    
    def __init__(self, lhs, rhs):
        self.lhs = lhs
        self.rhs = rhs

    def __repr__(self):
        return f"Sub({self.lhs}, {self.rhs})"

class With(Expr):
    def __init__(self, name, value, body):
        self.name = name
        self.value = value
        self.body = body
    def __repr__(self):
        return f"With({self.name}, {self.value}, {self.body})"
    
class Id(Expr):
    def __init__(self, name):
        self.name = name
    def __repr__(self):
        return f"Id(\"{self.name}\")"

class Fun(Expr):
    def __init__(self, param, body):
        self.param = param
        self.body = body
    def __repr__(self):
        return f"Fun({self.param}, {self.body})"

class App(Expr):
    def __init__(self, ftn, arg):
        self.ftn = ftn
        self.arg = arg

    def __repr__(self):
        return f"App({self.ftn}, {self.arg})"


""" Deffering Substitution """
class DefrdSub:
    pass

class MtSub(DefrdSub):
    def __init__(self):
        pass

    def __repr__(self):
        return "MtSub()"

class ASub(DefrdSub):
    def __init__(self, name, value, saved_ds):
        self.name = name       
        self.value = value     
        self.saved_ds = saved_ds # saved deferring substition
    def __repr__(self):
        return f"ASub({self.name}, {self.value}, {self.saved_ds})"