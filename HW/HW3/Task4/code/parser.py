from code.ast import *

def parse(sexpr: str) -> Expr:
    sexpr = sexpr.replace("{", " { ").replace("}", " } ")
    tokens = sexpr.split()
    if not tokens:
        raise Exception("Empty Input")
    ast = convert_tokens(tokens)
    return ast
    
def convert_tokens(tokens: list) -> Expr:
    if not tokens:
        raise ValueError("Unexpected EOF (End of File)")
        
    token = tokens.pop(0)
    
    if token == '{':
        head = tokens[0]
        
        # 1a. {+ lhs rhs}
        if head == '+':
            tokens.pop(0)
            lhs = convert_tokens(tokens); rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return Add(lhs, rhs)

        # 1b. {- lhs rhs}
        elif head == '-':
            tokens.pop(0)
            lhs = convert_tokens(tokens); rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return Sub(lhs, rhs)
        
        elif head == '=':
            tokens.pop(0)
            lhs = convert_tokens(tokens)
            rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return Eq(lhs, rhs)

        elif head == 'or':
            tokens.pop(0)
            lhs = convert_tokens(tokens)
            rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return OrOp(lhs, rhs)
            
        elif head == 'if':
            tokens.pop(0)
            test_e = convert_tokens(tokens)
            then_e = convert_tokens(tokens)
            else_e = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return IfExp(test_e, then_e, else_e)
        
        # 1c. {with {name value} body}
        elif head == 'with':
            tokens.pop(0)
            # {name value}
            if tokens.pop(0) != '{':
                raise ValueError("Expected '{' after 'with'")
            
            name = Id(tokens.pop(0)) 
            value_expr = convert_tokens(tokens)
            
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}' after with-binding")
            
            body_expr = convert_tokens(tokens)
            
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}' after with-body")
            
            return With(name, value_expr, body_expr)

        # 1d. {fun {param} body}
        elif head == 'fun':
            tokens.pop(0) # 'fun' 
            
            # {param}
            if tokens.pop(0) != '{': 
                raise ValueError("Expected '{' after 'fun'")
            param = Id(tokens.pop(0))
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}' after fun-param")
                
            # body expr
            body = convert_tokens(tokens)
            
            if tokens.pop(0) != '}': 
                raise ValueError("Expected '}' after fun-body")
            return Fun(param, body)

        # 1e. {ftn arg}
        else:
            ftn_expr = convert_tokens(tokens)
            arg_expr = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return App(ftn_expr, arg_expr)

    elif token == '}':
        raise ValueError("Unexpected '}'")

    else: # Num or Id
        try:
            return Num(int(token))
        except ValueError:
            return Id(token)
        