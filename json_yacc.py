import sys
import ply.yacc as yacc

from json_lex import tokens, lexer

start = 'json'

def formato(clave, modelo, estado, piso, area):
    return '%s, %s, %s, {%s, %s}' % (clave, modelo, estado, piso, area)

# Reglas de producción
def p_json(p):
    'json : cor_s content'
    p[0] = p[2]

def p_content(p):
    'content : obj_list cor_e'
    p[0] = p[1]

def p_obj_list_varios(p):
    'obj_list : obj_coma obj_list'
    p[0] = [p[1]] + p[2]

def p_obj_list_uno(p):
    'obj_list : inicio_objeto fin_objeto'
    p[0] = [formato(p[1][0], p[1][1], p[2][0], p[2][1][0], p[2][1][1])]

def p_obj(p):
    'obj : inicio_objeto fin_objeto'
    p[0] = formato(p[1][0], p[1][1], p[2][0], p[2][1][0], p[2][1][1])

def p_obj_coma(p):
    'obj_coma : obj coma'
    p[0] = p[1]

def p_inicio_objeto(p):
    'inicio_objeto : llave_s mitad_obj_1'
    p[0] = p[2]

def p_fin_objeto(p):
    'fin_objeto : mitad_obj_2 llave_e'
    p[0] = p[1]

def p_mitad_obj_1(p):
    'mitad_obj_1 : clave_coma modelo_coma'
    p[0] = (p[1], p[2])

def p_mitad_obj_2(p):
    'mitad_obj_2 : estado_coma ubicacion'
    p[0] = (p[1], p[2])

def p_clave_coma(p):
    'clave_coma : clave coma'
    p[0] = p[1]

def p_modelo_coma(p):
    'modelo_coma : modelo coma'
    p[0] = p[1]

def p_estado_coma(p):
    'estado_coma : estado coma'
    p[0] = p[1]

def p_piso_coma(p):
    'piso_coma : piso coma'
    p[0] = p[1]

def p_clave(p):
    'clave : clave_llave val_cla'
    p[0] = p[2]

def p_modelo(p):
    'modelo : modelo_llave val_mod'
    p[0] = p[2]

def p_estado(p):
    'estado : estado_llave val_est'
    p[0] = p[2]

def p_ubicacion(p):
    'ubicacion : ubicacion_llave ubicacion_obj'
    p[0] = p[2]

def p_piso(p):
    'piso : piso_llave val_pis'
    p[0] = p[2]

def p_area(p):
    'area : area_llave val_are'
    p[0] = p[2]

def p_ubicacion_obj(p):
    'ubicacion_obj : ubi_obj_1 ubi_obj_2'
    p[0] = (p[1], p[2])

def p_ubi_obj_1(p):
    'ubi_obj_1 : llave_s piso_coma'
    p[0] = p[2]

def p_ubi_obj_2(p):
    'ubi_obj_2 : area llave_e'
    p[0] = p[1]

def p_clave_llave(p):
    'clave_llave : clave_ter dos_pts'
    p[0] = p[1]

def p_modelo_llave(p):
    'modelo_llave : modelo_ter dos_pts'
    p[0] = p[1]

def p_estado_llave(p):
    'estado_llave : estado_ter dos_pts'
    p[0] = p[1]

def p_ubicacion_llave(p):
    'ubicacion_llave : ubicacion_ter dos_pts'
    p[0] = p[1]

def p_piso_llave(p):
    'piso_llave : piso_ter dos_pts'
    p[0] = p[1]

def p_area_llave(p):
    'area_llave : area_ter dos_pts'
    p[0] = p[1]

def p_coma(p):
    'coma : COMA'
    p[0] = p[1]

def p_dos_pts(p):
    'dos_pts : DOS_PTS'
    p[0] = p[1]

def p_cor_s(p):
    'cor_s : COR_S'
    p[0] = p[1]

def p_cor_e(p):
    'cor_e : COR_E'
    p[0] = p[1]

def p_llave_s(p):
    'llave_s : LLAVE_S'
    p[0] = p[1]

def p_llave_e(p):
    'llave_e : LLAVE_E'
    p[0] = p[1]

def p_clave_ter(p):
    'clave_ter : CLAVE'
    p[0] = p[1]

def p_modelo_ter(p):
    'modelo_ter : MODELO'
    p[0] = p[1]

def p_estado_ter(p):
    'estado_ter : ESTADO'
    p[0] = p[1]

def p_ubicacion_ter(p):
    'ubicacion_ter : UBICACION'
    p[0] = p[1]

def p_piso_ter(p):
    'piso_ter : PISO'
    p[0] = p[1]

def p_area_ter(p):
    'area_ter : AREA'
    p[0] = p[1]

def p_val_cla(p):
    'val_cla : VAL_CLA'
    p[0] = p[1]

def p_val_mod(p):
    'val_mod : VAL_MOD'
    p[0] = p[1]

def p_val_est(p):
    'val_est : VAL_EST'
    p[0] = p[1]

def p_val_pis(p):
    'val_pis : VAL_PIS'
    p[0] = p[1]

def p_val_are(p):
    'val_are : VAL_ARE'
    p[0] = p[1]

def p_error(p):
    parser.errores += 1
    if p is None:
        print("Error sintáctico: el archivo terminó antes de lo esperado")
    else:
        print("Error sintáctico: token inesperado %s ('%s')" % (p.type, p.value))


# Parser
parser = yacc.yacc()
parser.errores = 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python json_yacc.py <input_file> [output_file]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else 'salida.txt'

    with open(input_file, 'r', encoding='utf-8') as f:
        data = f.read()

    print("Input data:")
    print(data)

    result = parser.parse(data, lexer=lexer)

    if parser.errores == 0 and lexer.errores == 0:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('clave_equipo, modelo, estado, ubicacion{piso, area}\n')
            for linea in result:
                f.write(linea + '\n')
        print("Parsing completed successfully.")
        print("Registros convertidos: %d" % len(result))
    else:
        print(f"Parsing completed with {parser.errores + lexer.errores} errors.")
