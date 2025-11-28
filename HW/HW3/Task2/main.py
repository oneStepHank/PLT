"""
Solve my self : No
-> Argument handling for Python command-line execution and string tokenization in the parser.
-> Uses a pop-based (stack-like) approach for splitting tokens. (by GEMINI)
Time : 4hr 30mins
"""

import sys

from code.parser import parse
from code.interpreter import interp
from code.ast import MtSub

def main():
    args = sys.argv[1:]
    if not args:
        print("Usage: python main.py [-p] \"<FAE>\"")
        print("Example (interp): python main.py \"{+ 1 2}\"")
        print("Example (parse):  python main.py -p \"{with {x 5} x}\"")
        return
    
    parse_only = False
    if args[0] == '-p':
        parse_only = True
        args.pop(0)

    if not args:
        print("Error: No code code string provided.")
        return
        
    code_string = args[0]

    try:
        ast = parse(code_string)
        if parse_only:
            print(ast)
        else:
            result = interp(ast, MtSub())
            print(result)

    except Exception as e:
        print(f"Runtime Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()