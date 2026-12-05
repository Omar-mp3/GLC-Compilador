# GLC-Compilador

Este proyecto implementa un analizador léxico y sintáctico mediante una **Gramática Libre de Contexto (GLC)** para validar una base de datos en formato **JSON** y transformarla a un formato plano compacto tipo **TOON** (*Token Object Oriented Notation*) exportado a un archivo `.txt`.


## Control de equipo médico hospitalario
El archivo `equipos.json` modela el catálogo y ubicación operativa de equipo médico en una clínica/hospital. Cada registro tiene:

- **3 Campos simples (normales)**: `clave_equipo`, `modelo`, `estado`
- **1 campo anidado con 2 subcampos**: `ubicacion` (`piso`, `area`)
- **20 registros con claves/códigos compuestos** (`EQ-01-H1`, etc.) y algunos campos vacíos

## Estructura de Campos y Función

| Campo | Tipo | Función en el sistema |
| :--- | :--- | :--- |
| `clave_equipo` | Cadena (clave compuesta) | Identificador único del equipo (tipo de dispositivo, consecutivo y torre/unidad). |
| `modelo` | Cadena | Nombre o referencia comercial del dispositivo médico. |
| `estado` | Cadena | Disponibilidad operativa (`Activo`, `Mantenimiento`, `Inactivo` o vacío `""`). |
| `ubicacion` | Objeto anidado | Agrupa la localización física del equipo dentro del hospital. |
| `ubicacion.piso` | Cadena | Nivel o piso donde se encuentra asignado (`Piso 1`, `Piso 2`, etc.). |
| `ubicacion.area` | Cadena | Departamento o sala específica (`Urgencias`, `Quirofano`, `UCI`, etc.). |

---
## Instalar dependencias y activar ambiente virtual

```bash
# Desde la raíz del proyecto

# Windows
python -m venv .venv

.venv\Scripts\Activate.ps1

# Unix
python3 -m venv .venv

source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

## Uso del proyecto

Es el mismo comando tanto para `json_lex.py` como para `json_yacc.py`

```bash
# Windows
python json_lex.py equipos.json

# Unix
python3 json_lex.py equipos.json
```
