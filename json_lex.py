import sys
import re
import ply.lex as lex

tokens = (
    'COR_S', 'COR_E', 'COMA', 'LLAVE_S', 'LLAVE_E', 'DOS_PTS',
    'CLAVE', 'MODELO', 'ESTADO', 'UBICACION', 'PISO', 'AREA',
    'VAL_CLA', 'VAL_MOD', 'VAL_EST', 'VAL_PIS', 'VAL_ARE',
)

# Expresiones regulares de las terminales
def t_CLAVE(t):
    r'"clave_equipo"'
    t.lexer.llave = 'CLAVE'
    return t

def t_MODELO(t):
    r'"modelo"'
    t.lexer.llave = 'MODELO'
    return t

def t_ESTADO(t):
    r'"estado"'
    t.lexer.llave = 'ESTADO'
    return t

def t_UBICACION(t):
    r'"ubicacion"'
    t.lexer.llave = 'UBICACION'
    return t

def t_PISO(t):
    r'"piso"'
    t.lexer.llave = 'PISO'
    return t

def t_AREA(t):
    r'"area"'
    t.lexer.llave = 'AREA'
    return t

# Expresiones regulares de los símbolos
t_COMA = r','
t_DOS_PTS = r':'
t_COR_S = r'\['
t_COR_E = r'\]'
t_LLAVE_S = r'\{'
t_LLAVE_E = r'\}'

# Expresiones regulares de los valores
valores = {
    'CLAVE':  ('VAL_CLA', r'"[A-Z][A-Z][A-Z]-[0-9][0-9][0-9]-T[0-9]"'),
    'MODELO': ('VAL_MOD', r'"[A-Za-z0-9 ][A-Za-z0-9 ]*"'),
    'ESTADO': ('VAL_EST', r'"(Activo|Inactivo|Mantenimiento|)"'),
    'PISO':   ('VAL_PIS', r'"Piso [0-9][0-9]*"'),
    'AREA':   ('VAL_ARE', r'"[A-Za-z ]*"'),
}

def t_VAL_MOD(t):
    r'"[A-Za-z0-9 -]*"'
    llave = getattr(t.lexer, 'llave', None)
    if llave not in valores:
        print("Error léxico: valor %s fuera de lugar" % t.value)
        t.lexer.errores += 1
        return None
    tipo, er = valores[llave]
    if not re.fullmatch(er, t.value):
        print("Error léxico: %s no es un %s válido" % (t.value, tipo))
        t.lexer.errores += 1
        return None
    t.type = tipo
    t.value = t.value[1:-1]
    return t

t_ignore = ' \t\n\r'

def t_error(t):
    print("Error léxico: símbolo no permitido '%s'" % t.value[0])
    t.lexer.errores += 1
    t.lexer.skip(1)

# Lexer 

lexer = lex.lex()
lexer.errores = 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python json_lex.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    with open(input_file, 'r', encoding='utf-8') as f:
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
