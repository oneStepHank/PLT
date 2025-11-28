from code.ast import *
def lookup(name_id: Id, ds: DefrdSub) -> ExprValue:
    """
    [contract] lookup: Id, DefrdSub -> ExprValue
    [purpose] Find the value bound to the identifier (name_id) in the environment (ds).
    """
    # EMPTY substitution
    if isinstance(ds, MtSub):
        raise ValueError(f"Free identifier: {name_id.name}")
    
    # 2. Substitution case
    elif isinstance(ds, ASub):
        if ds.name.name == name_id.name:
            return ds.value
        else:
            return lookup(name_id, ds.saved_ds)
    
    else:
        raise TypeError(f"Invalid environment type: {ds}")
    
def num_operator(op):
    def func_detail(lhs_val: ExprValue, rhs_val: ExprValue) -> NumV:
        if not (isinstance(lhs_val, NumV) and isinstance(rhs_val, NumV)):
            raise TypeError("Expected numerical expressions")
        
        # op(lambda x, y: x + y)
        return NumV(op(lhs_val.n, rhs_val.n))
    
    return func_detail

num_add = num_operator(lambda x, y: x + y)
num_sub = num_operator(lambda x, y: x - y)
num_mul = num_operator(lambda x, y: x * y)