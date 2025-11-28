from code.ast import *

def parse(sexpr: str) -> Expr:
    """
    [Contract] : parse: String -> Expr
    [purpose] : to convert an S-expression string (Concrete Syntax) into an Abstract Syntax Tree (Expr).
    """
    sexpr = sexpr.replace("{", " { ").replace("}", " } ")
    tokens = sexpr.split()
    if not tokens:
        raise Exception("Empty Input")
    ast = convert_tokens(tokens)
    return ast
    
def convert_tokens(tokens: list) -> Expr:
    # tocken is empty -> error
    if not tokens:
        raise ValueError("Unexpected EOF (End of File)")
    # tocken_header check    
    token = tokens.pop(0)
    
    if token == '{':
        head = tokens[0]
        
        # {+ lhs rhs}
        if head == '+':
            tokens.pop(0) 
            lhs = convert_tokens(tokens); rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}': 
                raise ValueError("Expected '}'")
            return Add(lhs, rhs)

        # {- lhs rhs}
        elif head == '-':
            tokens.pop(0) 
            lhs = convert_tokens(tokens); rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return Sub(lhs, rhs)
        
        # {with {name value} body} => FAE Desugaring
        elif head == 'with':
            tokens.pop(0)
            
            # {name value} parsing
            if tokens.pop(0) != '{':
                raise ValueError("Expected '{' after 'with'")
            name = Id(tokens.pop(0)) # Name(Id)
            value_expr = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}' after with-binding")
            
            # body parsing
            body_expr = convert_tokens(tokens)
            
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}' after with-body")
            
            # return App(Fun(name, body), value) 
            return App(Fun(name, body_expr), value_expr)

        # {fun {param} body}
        elif head == 'fun':
            tokens.pop(0)
            
            # {param} parsing
            if tokens.pop(0) != '{':
                raise ValueError("Expected '{' after 'fun'")
            param = Id(tokens.pop(0))
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}' after fun-param")
                
            # body paring
            body = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}' after fun-body")
            return Fun(param, body)

        # {ftn arg}
        else:
            ftn_expr = convert_tokens(tokens)
            arg_expr = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return App(ftn_expr, arg_expr)
    elif token == '}':
        raise ValueError("Unexpected '}'")
    else: # <ID> or <Num> case check
        try:
            return Num(int(token))
        except ValueError:
            return Id(token)
        