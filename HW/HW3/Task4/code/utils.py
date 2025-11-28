from code.ast import *

"""
[contract] lookup: Id, DefrdSub -> ExprValue
[purpose] Resolve an identifier under a deferred substitution environment. Return the bound ExprValue
         or raise NameError if the identifier is unbound.
[tests]
1) lookup(Id("x"), ASub(Id("x"), NumV(1), EmptySub())) -> NumV(1)
2) lookup(Id("y"), EmptySub()) -> raises NameError
3) lookup(Id("f"), ASub(Id("g"), NumV(1), ASub(Id("f"), BoolV(True), EmptySub()))) -> BoolV(True)
"""
def lookup(name_id: Id, ds: DefrdSub) -> ExprValue:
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
"""
[contract] num_add/num_sub/num_mul: NumV, NumV -> NumV
[purpose] Perform numeric arithmetic on NumV values. Each function checks that both arguments are NumV
         and returns a new NumV with the correct result. Raise TypeError on wrong types.
[tests]
1) num_add(NumV(2), NumV(3)) -> NumV(5)
2) num_sub(NumV(5), NumV(2)) -> NumV(3)
3) num_mul(NumV(3), NumV(4)) -> NumV(12)
"""
num_add = num_operator(lambda x, y: x + y)
num_sub = num_operator(lambda x, y: x - y)
num_mul = num_operator(lambda x, y: x * y)


"""
[contract] free_vars: Expr -> set[str]
[purpose] Compute the set of free variable names in the given expression.
[tests]
1) free_vars(Num(1)) -> set()
2) free_vars(Id("x")) -> {"x"}
3) free_vars(Fun(Id("x"), Add(Id("x"), Id("y")))) -> {"y"}
"""
def free_vars(expr: Expr, bound_set: set) -> set:
    if isinstance(expr, Num):
        return set()
    
    if isinstance(expr, BoolE):
        return set()

    elif isinstance(expr, Id):
        if expr.name not in bound_set:
            return {expr.name}
        return set()

    elif isinstance(expr, (Add, Sub, Mul, Eq, OrOp)):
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

"""
[contract] isRecursion: Id, Expr -> bool
[purpose] Determine whether the given binding name occurs free in the value expression.
[tests]
1) isRecursion(Id("f"), Fun(Id("x"), App(Id("f"), Id("x")))) -> True
2) isRecursion(Id("x"), Num(1)) -> False
3) isRecursion(Id("y"), With(Id("y"), Num(1), Id("y"))) -> False 
"""
def isRecursion(name: Id, val: Expr) -> bool:
    fvs_in_val = free_vars(val, set())
    return name.name in fvs_in_val

"""
[contract] build_mk_rec_ast: None -> Expr
[purpose] Build and return the AST for the standard mk-rec combinator used to implement recursion.
"""
def build_mk_rec_ast() -> Expr:
    f_body = Fun(Id("x"), App(App(Id("fY"), Id("fY")), Id("x")))
    fX_body = With(Id("f"), f_body, App(Id("body-proc"), Id("f")))
    fX_val = Fun(Id("fY"), fX_body)
    body_proc_body = With(Id("fX"), fX_val, App(Id("fX"), Id("fX")))
    mk_rec_def = Fun(Id("body-proc"), body_proc_body)
    
    return mk_rec_def

"""
[contract] desugar: Expr -> Expr
[purpose] Top-level desugaring: wrap the desugared program so that mk-rec is available as 'mk-rec'.
[tests]
1) desugar(Num(1)) -> App(Fun(Id("mk-rec"), Num(1)), mk_rec_ast)
2) desugar(With(...)) -> App(Fun(Id("mk-rec"), desugared-with), mk_rec_ast)
"""
def desugar(expr: Expr) -> Expr:
    mk_rec_definition = build_mk_rec_ast()
    desugared_body = desugar_walker(expr)
    return App(Fun(Id("mk-rec"), desugared_body), mk_rec_definition)


"""
[contract] desugar_walker: Expr -> Expr
[purpose] Transform syntactic sugar constructs into core language forms (e.g. With -> App(Fun(...), ...))
         and handle special desugaring for recursive with (mk-rec) when needed.
[tests]
1) desugar_walker(Num(1)) -> Num(1)
2) desugar_walker(With(Id("x"), Num(5), Add(Id("x"), Num(1)))) -> App(Fun(Id("x"), Add(Id("x"), Num(1))), Num(5))
3) desugar_walker(Fun(Id("x"), Add(Id("x"), Num(1)))) -> Fun(Id("x"), Add(Id("x"), Num(1)))
"""
def desugar_walker(expr: Expr) -> Expr:
    if isinstance(expr, (Num, Id, BoolE)):
        return expr

    elif isinstance(expr, (Add, Sub, Mul, Eq, OrOp)):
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