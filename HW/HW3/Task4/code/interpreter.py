from code.ast import *
from code.utils import *

"""
[contract] interp: Expr, DefrdSub -> ExprValue
[purpose] Evaluate an AST (Expr) under a deferred substitution environment (DefrdSub).
         Returns an ExprValue such as NumV, BoolV, or ClosureV. Raises TypeError for mismatches.
[tests]
1) interp(Num(42), MtSub()) -> NumV(42)
2) interp(BoolE(True), MtSub()) -> BoolV(True)
3) interp(Add(Num(2), Num(3)), MtSub()) -> NumV(5)
4) interp(IfExp(Eq(Num(0), Num(0)), Num(1), Num(2)), MtSub()) -> NumV(1)
5) interp(App(Fun(Id('x'), Add(Id('x'), Num(1))), Num(4)), MtSub()) -> NumV(5)
"""
def interp(expr: Expr, ds: DefrdSub) -> ExprValue:
    match expr:
        case Num(n): return NumV(n)
        case BoolE(v): return BoolV(v)
        case ArithmeticExpr(lhs, rhs) as arithmetic_expr:
            lhs_e = interp(lhs,ds); rhs_e = interp(rhs, ds)
            match arithmetic_expr:
                case Add(): return num_add(lhs_e,rhs_e)
                case Sub(): return num_sub(lhs_e,rhs_e)
                case Mul(): return num_mul(lhs_e,rhs_e)
                case _: raise TypeError(f"Arithmetics Expression Error: {arithmetic_expr}") 
        case CompareExpr(lhs, rhs) as compare_expr:
            match compare_expr:
                case Eq(): 
                    lhs_e = interp(lhs,ds); rhs_e = interp(rhs, ds)
                    if(not isinstance(lhs_e, NumV) or not isinstance(rhs_e, NumV)):
                        raise TypeError(f"Compare expression type: {compare_expr} error")
                    return BoolV(lhs_e.n == rhs_e.n)
                case OrOp():
                    lhs_e = interp(lhs,ds)
                    if not isinstance(lhs_e, BoolV): raise  TypeError(f"Not Bool Expression: {lhs_e}")
                    match lhs_e:
                        case BoolV(True): return BoolV(True)
                        case _: 
                            rhs_e = interp(rhs, ds)
                            if not isinstance(rhs_e, BoolV): raise TypeError(f"Not Bool Expression: {rhs_e}")
                            return rhs_e
        case Id(): return lookup(expr, ds)
        case With(name, value, body): 
            v_val = interp(value, ds)
            return interp(body, ASub(name, v_val, ds))
        case Fun(p,b): return ClosureV(p,b,ds)
        case App(fn, arg): 
            f_val = interp(fn,ds); a_val = interp(arg, ds)
            match f_val:
                case ClosureV(p,b,ds2): return interp(b, ASub(p, a_val,ds2))
                case _: raise TypeError("Expected a function")
        case IfExp(t, te, ee):
            test_expr = interp(t,ds)
            match test_expr:
                case BoolV(True): return interp(te,ds)
                case BoolV(False): return interp(ee,ds)
                case _: raise TypeError(f"Invalid expression type: {expr}") 
        case _: raise TypeError(f"Invalid expression type: {expr}") 
    