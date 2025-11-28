from code.ast import *

"""
[contract] parse: str -> Expr
[purpose] Convert a source S-expression string into an AST (Expr). This function performs basic tokenization
          (splitting braces and whitespace) and then delegates to convert_tokens for recursive parsing.
[tests]
1) parse("") -> raises Exception("Empty Input")
2) parse("42") -> Num(42)
3) parse("true") -> BoolE(True)
4) parse("{+ 1 2}") -> Add(Num(1), Num(2))
5) parse("{with {x 5} {+ x 1}}") -> With(Id("x"), Num(5), Add(Id("x"), Num(1)))
"""
def parse(sexpr: str) -> Expr:
    sexpr = sexpr.replace("{", " { ").replace("}", " } ")
    tokens = sexpr.split()
    if not tokens:
        raise Exception("Empty Input")
    ast = convert_tokens(tokens)
    return ast

"""
[contract] convert_tokens: list[str] -> Expr
[purpose] Given a token list (from parse), recursively consume tokens to build an AST node.
         Raises ValueError on unexpected EOF or malformed constructs.
         use for parse function
[tests]
1) convert_tokens(["42"]) -> Num(42)
2) convert_tokens(["{", "+", "1", "2", "}"]) -> Add(Num(1), Num(2))
3) convert_tokens(["{", "if", "true", "1", "0", "}"]) -> IfExp(BoolE(True), Num(1), Num(0))
"""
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
        
        # 1c. {* lhs rhs}
        elif head == '*':
            tokens.pop(0)
            lhs = convert_tokens(tokens); rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return Mul(lhs, rhs)
        
        # 1d. {= lhs rhs}
        elif head == '=':
            tokens.pop(0)
            lhs = convert_tokens(tokens); rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return Eq(lhs, rhs)

        # 1e. {or lhs rhs}
        elif head == 'or':
            tokens.pop(0)
            lhs = convert_tokens(tokens)
            rhs = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return OrOp(lhs, rhs)
        
        #2 {if test_expr then_expr else_expr}
        elif head == 'if':
            tokens.pop(0)
            test_e = convert_tokens(tokens); then_e = convert_tokens(tokens); else_e = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return IfExp(test_e, then_e, else_e)
        
        # 3. {with {id val_expr} body}
        elif head == 'with':
            tokens.pop(0)
            # {expr} -> {id val_expr}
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

        # 4. {fun {param} body}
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
            ftn_expr = convert_tokens(tokens); arg_expr = convert_tokens(tokens)
            if tokens.pop(0) != '}':
                raise ValueError("Expected '}'")
            return App(ftn_expr, arg_expr)

    elif token == '}':
        raise ValueError("Unexpected '}'")

    else: # Num or Id or Bool
        # Boolean Type
        if token == 'True' or token == 'true':
            return BoolE(True)
        elif token == 'False' or token == 'false': 
            return BoolE(False)
        try:
            return Num(int(token))
        except ValueError:
            return Id(token)
        