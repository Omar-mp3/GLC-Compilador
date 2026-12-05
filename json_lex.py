import sys
import ply.lex as lex

tokens = ()

# Expresiones regulares de las terminales
t_CLAVE_TER = r'"clave_equipo"'
t_MODELO_TER = r'"modelo"'
t_ESTADO_TER = r'"estado"'
t_UBICACION_TER = r'"ubicacion"'
t_PISO_TER = r'"piso"'
t_AREA_TER = r'"area"'

# Expresiones regulares de los símbolos
t_COMA = r','
t_DOS_PTS = r':'
t_COR_S = r'\['
t_COR_E = r'\]'
t_LLAVE_S = r'\{'
t_LLAVE_E = r'\}'

# Expresiones regulares de los valores
t_VAL_CLA = r'"[A-Z]{3}-\d{3}-[A-Z]{3}"'
t_VAL_MOD = r'"[A-Za-z0-9 ]+"'
t_VAL_EST = r'"Activo|Inactivo|Mantenimiento|"'
t_VAL_PIS = r'"Piso \d+"'
t_VAL_ARE = r'"[A-Za-z ]+"'

t_ignore = ' \t\n\r'  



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

