import sys
import ply.yacc as yacc

from json_lex import tokens

start = ''

# Reglas de producción


# Parser
parser = yacc.yacc()
parser.errores = 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python json_yacc.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    with open(input_file, 'r') as f:
        data = f.read()

    print("Input data:")
    print(data)

    result = parser.parse(data)

    if parser.errores == 0:
        print("Parsing completed successfully.")
    else:
        print(f"Parsing completed with {parser.errores} errors.")