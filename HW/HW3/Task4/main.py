# main.py

import sys

from code.parser import parse
from code.interpreter import interp
from code.ast import MtSub
from code.utils import desugar

def main():
    """
    [purpose]
     - Handles command-line arguments (CLI).
     - Checks for the '-p' option to run only the parser or to run the interpreter as well.
    """
    args = sys.argv[1:]
    
    if not args:
        print("Usage: python main.py [-p] \"<FAE>\"")
        print("Example (interp): python main.py \"{+ 1 2}\"")
        print("Example (parse):  python main.py -p \"{with {x 5} x}\"")
        return

    # 2. '-p' (parse-only) flag check
    parse_only = False
    if args[0] == '-p':
        parse_only = True
        args.pop(0) # "-p" flags remove

    if not args:
        print("Error: No code code string provided.")
        return
        
    code_string = args[0]
    try:
        ast = parse(code_string)
        
        if parse_only:
            print(ast)
        else:
            desugared_ast = desugar(ast)
            
            result = interp(desugared_ast, MtSub()) 
            print(result)

    except Exception as e:
        print(f"Runtime Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()