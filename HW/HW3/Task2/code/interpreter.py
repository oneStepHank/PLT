from code.ast import *
from code.utils import *

def interp(expr: Expr, ds: DefrdSub) -> ExprValue:
    """
    [contract] interp: Expr, DefrdSub -> ExprValue
    [purpose] To evaluate an Abstract Syntax Tree (Expr) within a given environment (ds) and return a value (ExprValue).
    """
    if isinstance(expr, Num):
        return NumV(expr.n)

    elif isinstance(expr, Add):
        lhs_val = interp(expr.lhs, ds)
        rhs_val = interp(expr.rhs, ds)
        return num_add(lhs_val, rhs_val)

    elif isinstance(expr, Sub):
        lhs_val = interp(expr.lhs, ds)
        rhs_val = interp(expr.rhs, ds)
        return num_sub(lhs_val, rhs_val)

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

    else:
        raise TypeError(f"Invalid expression type: {expr}")