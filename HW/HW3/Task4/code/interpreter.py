from code.ast import *
from code.utils import *

"""
    [contract] interp: Expr, DefrdSub -> ExprValue
    [purpose] Evaluate an abstract syntax tree (Expr) within the environment.
"""
def interp(expr: Expr, ds: DefrdSub) -> ExprValue:
    if isinstance(expr, Num):
        return NumV(expr.n)
    elif isinstance(expr, Add):
        return num_add(interp(expr.lhs, ds), interp(expr.rhs, ds))
    elif isinstance(expr, Sub):
        return num_sub(interp(expr.lhs, ds), interp(expr.rhs, ds))
    elif isinstance(expr, Id):
        return lookup(expr, ds)
    elif isinstance(expr, Fun):
        return ClosureV(expr.param, expr.body, ds)
    elif isinstance(expr, App):
        f_val = interp(expr.ftn, ds)
        a_val = interp(expr.arg, ds)
        if not isinstance(f_val, ClosureV):
            raise TypeError("Expected a function")
        new_ds = ASub(f_val.param, a_val, f_val.ds)
        return interp(f_val.body, new_ds)
    
    elif isinstance(expr, With):
        a_val = interp(expr.value, ds)
        new_ds = ASub(expr.name, a_val, ds)
        return interp(expr.body, new_ds)

    elif isinstance(expr, Eq):
        l_val = interp(expr.lhs, ds)
        r_val = interp(expr.rhs, ds)
        if not (isinstance(l_val, NumV) and isinstance(r_val, NumV)):
            raise TypeError(f"Expected numbers for '=', got {l_val}, {r_val}")
        return BoolV(l_val.n == r_val.n)

    elif isinstance(expr, OrOp):
        l_val = interp(expr.lhs, ds)
        if not isinstance(l_val, BoolV):
            raise TypeError(f"Expected boolean for 'or' lhs, got {l_val}")
        
        if l_val.v:
            return BoolV(True)
        else:
            r_val = interp(expr.rhs, ds)
            if not isinstance(r_val, BoolV):
                raise TypeError(f"Expected boolean for 'or' rhs, got {r_val}")
            return r_val

    elif isinstance(expr, IfExp):
        test_val = interp(expr.test, ds)
        if not isinstance(test_val, BoolV):
            raise TypeError(f"Expected boolean for 'if' test, got {test_val}")
        
        if test_val.v:
            return interp(expr.then_e, ds)
        else:
            return interp(expr.else_e, ds)
    else:
        raise TypeError(f"Invalid expression type: {expr}")