from code.ast import *

def lookup(name_id: Id, ds: DefrdSub) -> ExprValue:
    """
    [contract] lookup: Id, DefrdSub -> ExprValue
    [purpose] Find the value bound to identifier (name_id) in environment (ds).
    """
    # 1. If the environment is empty (MtSub)
    if isinstance(ds, MtSub):
        raise ValueError(f"Free identifier: {name_id.name}")
    
    # 2. If the environment is ASub
    elif isinstance(ds, ASub):
        # Check if the current environment's name matches the name we're looking for
        if ds.name.name == name_id.name:
            return ds.value
        # Otherwise, look up in the previous environment (saved_ds)
        else:
            return lookup(name_id, ds.saved_ds)
    
    else:
        raise TypeError(f"Invalid environment type: {ds}")
    
def num_operator(op):
    """
    [purpose] Given an operator (op) to apply to two NumV, 
              return a function that handles two ExprValue.
    """
    def operator_func(lhs_val: ExprValue, rhs_val: ExprValue) -> NumV:
        if not (isinstance(lhs_val, NumV) and isinstance(rhs_val, NumV)):
            raise TypeError("Expected numerical expressions")
        
        # Apply op (e.g., lambda x, y: x + y) to the .n values of lhs and rhs
        return NumV(op(lhs_val.n, rhs_val.n))
    
    return operator_func

# Define num_add, num_sub, and num_mul using num_operator
num_add = num_operator(lambda x, y: x + y)
num_sub = num_operator(lambda x, y: x - y)
num_mul = num_operator(lambda x, y: x * y)

def free_vars(expr: Expr, bound_set: set) -> set:
    if isinstance(expr, Num):
        return set()
    
    if isinstance(expr, BoolV):
        return set()

    elif isinstance(expr, Id):
        if expr.name not in bound_set:
            return {expr.name}
        return set()

    elif isinstance(expr, (Add, Sub, Eq, OrOp)):
        return free_vars(expr.lhs, bound_set) | free_vars(expr.rhs, bound_set)
    
    elif isinstance(expr, IfExp):
        return free_vars(expr.test, bound_set) | \
               free_vars(expr.then_e, bound_set) | \
               free_vars(expr.else_e, bound_set)

    elif isinstance(expr, Fun):
        new_bound_set = bound_set | {expr.param.name}
        return free_vars(expr.body, new_bound_set)

    elif isinstance(expr, App):
        return free_vars(expr.ftn, bound_set) | free_vars(expr.arg, bound_set)
    
    elif isinstance(expr, With):
        val_fvs = free_vars(expr.value, bound_set)
        body_fvs = free_vars(expr.body, bound_set | {expr.name.name})
        return val_fvs | body_fvs
    
    else:
        raise TypeError(f"Unknown expression for free_vars: {expr}")


def isRecursion(name: Id, val: Expr) -> bool:
    fvs_in_val = free_vars(val, set())
    return name.name in fvs_in_val

def build_mk_rec_ast() -> Expr:
    f_body = Fun(Id("x"), App(App(Id("fY"), Id("fY")), Id("x")))
    fX_body = With(Id("f"), f_body, App(Id("body-proc"), Id("f")))
    fX_val = Fun(Id("fY"), fX_body)
    body_proc_body = With(Id("fX"), fX_val, App(Id("fX"), Id("fX")))
    mk_rec_def = Fun(Id("body-proc"), body_proc_body)
    
    return mk_rec_def

def desugar(expr: Expr) -> Expr:
    mk_rec_definition = build_mk_rec_ast()
    desugared_body = desugar_walker(expr)
    return App(Fun(Id("mk-rec"), desugared_body), mk_rec_definition)


def desugar_walker(expr: Expr) -> Expr:
    if isinstance(expr, (Num, Id)):
        return expr

    elif isinstance(expr, (Add, Sub, Eq, OrOp)):
        return expr.__class__(desugar_walker(expr.lhs), desugar_walker(expr.rhs))
    
    elif isinstance(expr, IfExp):
        return IfExp(desugar_walker(expr.test), 
                     desugar_walker(expr.then_e), 
                     desugar_walker(expr.else_e))
    
    elif isinstance(expr, Fun):
        return Fun(expr.param, desugar_walker(expr.body))
    
    elif isinstance(expr, App):
        return App(desugar_walker(expr.ftn), desugar_walker(expr.arg))

    elif isinstance(expr, With):
        
        if isRecursion(expr.name, expr.value):
            rec_fun_wrapper = Fun(expr.name, desugar_walker(expr.value))
            mk_rec_call = App(Id("mk-rec"), rec_fun_wrapper)
            return With(expr.name, mk_rec_call, desugar_walker(expr.body))
        
        else:
            return App(Fun(expr.name, desugar_walker(expr.body)), 
                       desugar_walker(expr.value))

    else:
        raise TypeError(f"Unknown expression for desugar_walker: {expr}")