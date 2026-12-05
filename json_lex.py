import sys
import ply.lex as lex

tokens = ()

# Expresiones regulares



# Lexer 

lexer = lex.lex()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python json_lex.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    with open(input_file, 'r') as f:
        data = f.read()

    print("Input data:")
    print(data)

    lexer.input(data)

    lst_tokens = []

    for tok in lexer:
        print(tok)
        print(tok.value)
        lst_tokens.append(tok)

    print("List of tokens:")
    for token in lst_tokens:
        print(token)

