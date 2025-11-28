# main.py

import sys

from code.parser import parse
from code.interpreter import interp
from code.ast import MtSub
from code.utils import desugar

def main():
    """
    [purpose]
     - Handles command-line arguments (CLI) and execution modes.
     - Modes: Default (Interp), -p (Parse Only), -d (Desugar Only).
    """
    args = sys.argv[1:]
    
    if not args:
        print("Usage: python main.py [-p|-d] \"<RFAE_code>\"")
        print("Example (interp): python main.py \"{+ 1 2}\"")
        print("Example (parse):  python main.py -p \"{with {x 5} x}\"")
        print("Example (desugar):python main.py -d \"{with {f {fun {n} {f n}}} {f 1}}\"")
        return
    parse_only = False
    desugar_only = False

    if '-p' in args:
        parse_only = True
        args.remove('-p')
    if '-d' in args:
        desugar_only = True
        args.remove('-d')

    if parse_only and desugar_only:
        print("Error: Cannot use both -p (Parse Only) and -d (Desugar Only).", file=sys.stderr)
        sys.exit(1)

    if not args:
        print("Error: No code string provided.", file=sys.stderr)
        sys.exit(1)
        
    code_string = args[0]
    
    try:
        ast = parse(code_string)
        
        if parse_only:
            # Mode 1: -p
            print(f"--- Parsed AST (Original RFAE) ---")
            print(ast)
            
        elif desugar_only:
            # Mode 2: -d
            desugared_ast = desugar(ast)
            print(f"--- Desugared AST (FAE w/ mk-rec) ---")
            print(desugared_ast)
            
        else:
            desugared_ast = desugar(ast)
            result = interp(desugared_ast, MtSub()) 
            print(result)

    except Exception as e:
        print(f"Runtime Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()