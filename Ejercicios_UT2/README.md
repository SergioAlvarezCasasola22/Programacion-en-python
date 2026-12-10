# UT2: Gestión y análisis de datos con Python

Este proyecto reúne ejercicios para aprender a **guardar, recuperar, limpiar, transformar y analizar datos** con Python. Se trabajará con archivos de texto, CSV y JSON, y se generarán resultados en distintos formatos.

## Estructura del proyecto

```text
ut2_python_datos/
├── .venv/                         # Entorno virtual (no subir a GitHub)
├── .github/
│   └── copilot-instructions.md    # Reglas de Copilot para este repositorio
├── datos/                         # Entradas: alumnos.txt, equipos.csv,
│                                  # inventario.json, etc.
├── ejercicios/                    # Scripts: ejercicio01_texto.py,
│                                  # ejercicio02_rutas.py, etc.
├── resultados/                    # Salidas generadas: CSV, JSON, Excel y logs
├── .env                           # Claves privadas (no subir a GitHub)
├── .gitignore
├── requirements.txt               # Dependencias del proyecto
└── README.md
```

## Requisitos

- Python 3.11 o posterior.
- Una terminal. Git es necesario si vas a clonar el repositorio.

Comprueba que Python está disponible en Windows:

```powershell
py --version
```

Los ejercicios no necesitan paquetes externos ni crear un entorno virtual. `pathlib` forma parte de Python y se usa para resolver las rutas de los archivos desde la carpeta del proyecto.

## Ejecutar un ejercicio

Con el entorno virtual activado, ejecuta los scripts desde la raíz del proyecto. Por ejemplo:

```powershell
py ejercicios/bloque05_json_api/ejercicio05_csv_a_json.py
```

Coloca los archivos de entrada en `datos/` y guarda los resultados generados en `resultados/`. Consulta cada ejercicio para conocer los archivos que necesita.

## Ejercicios organizados por bloques

```text
ejercicios/
├── bloque02_archivos_texto/
├── bloque03_rutas/
├── bloque04_csv/
└── bloque05_json_api/
```

- `bloque02_archivos_texto/`: usuarios en TXT y escritura de registros.
- `bloque03_rutas/`: exploración de archivos, tamaños, búsqueda y organización por extensión.
- `bloque04_csv/`: lectura, escritura, funciones y menú con CSV.
- `bloque05_json_api/`: usuarios JSON, conversión CSV a JSON, API REST y menú integrado.

## Prácticas de rutas y archivos

Ejecuta estos ejercicios desde la raíz de `Ejercicios_UT2`. Los tres primeros usan la ruta relativa `datos/`; el cuarto y el quinto calculan la ruta del proyecto con `BASE_DIR` y funcionan aunque se ejecuten desde otra carpeta.

```powershell
py ejercicios\bloque03_rutas\ejercicio01_explorador.py
py ejercicios\bloque03_rutas\ejercicio02_tamanos.py
py ejercicios\bloque03_rutas\ejercicio03_buscar_extension.py
py ejercicios\bloque03_rutas\ejercicio04_buscar_extension_base_dir.py
py ejercicios\bloque03_rutas\ejercicio05_organizar_por_extension.py
```

- `ejercicio01_explorador.py` crea `datos/` si hace falta y muestra los archivos directos de esa carpeta.
- `ejercicio02_tamanos.py` muestra el tamaño en KB y el archivo más grande.
- `ejercicio03_buscar_extension.py` pide `.csv` o `.json` y usa `glob()` para filtrar.
- `ejercicio04_buscar_extension_base_dir.py` repite la búsqueda usando `BASE_DIR`.
- `ejercicio05_organizar_por_extension.py` copia archivos `.csv`, `.json` y `.txt` a sus subcarpetas en `resultados/`.

El último ejercicio no sobrescribe una copia que ya exista con el mismo nombre: la omite y avisa. `shutil.copy2()` por sí solo reemplazaría silenciosamente ese archivo de destino, así que el ejercicio comprueba antes si ya existe.

## Bloque 4: CSV, funciones y programación defensiva

Los ejercicios usan únicamente `csv` y `pathlib`, y buscan las rutas desde `BASE_DIR`. El CSV principal es `datos/equipos.csv`; el ejercicio de funciones prueba los precios incorrectos con `datos/equipos_prueba.csv`.

```powershell
py ejercicios\bloque04_csv\ejercicio04_lectura.py
py ejercicios\bloque04_csv\ejercicio04_escritura.py
py ejercicios\bloque04_csv\ejercicio04_funciones.py
py ejercicios\bloque04_csv\ejercicio04_menu.py
```

`ejercicio04_escritura.py` añade un equipo al CSV principal en modo `a`; el menú también puede añadir o dar de baja equipos si eliges esas opciones. La baja reescribe el archivo completo tras cargarlo y actualizar el registro.

## Bloque 5: JSON y consumo de APIs

Los scripts del bloque 5 están separados en `ejercicios/bloque05_json_api/`:

```powershell
py ejercicios\bloque05_json_api\ejercicio05_usuarios.py
py ejercicios\bloque05_json_api\ejercicio05_csv_a_json.py
py ejercicios\bloque05_json_api\ejercicio05_api.py
py ejercicios\bloque05_json_api\ejercicio05_menu.py
```

## Programas de usuarios

- `ejercicios/bloque02_archivos_texto/ejercicio02_registro_usuario`: pide un nombre y un departamento y los añade a `datos/usuarios.txt`, con un usuario por línea. Si se ejecuta varias veces, conserva los usuarios anteriores.
- `ejercicios/bloque02_archivos_texto/ejercicio02_mostrar_usuarios`: lee `datos/usuarios.txt`, muestra cada usuario numerado, presenta el total y cuenta los usuarios de cada departamento usando un diccionario.
- `ejercicios/bloque02_archivos_texto/ejercicio02_usuario_por_departamento.py`: agrupa y muestra los nombres de los usuarios bajo su departamento.
- `ejercicios/bloque02_archivos_texto/ejercicio02_mini_logger`: escribe dos mensajes con nivel en `resultados/app.log`.
- `ejercicios/bloque02_archivos_texto/ejercicio02_mini_logger_simple`: versión reducida del mini-logger; escribe un mensaje de ejemplo en el mismo archivo.

Puedes ejecutar estos programas desde la carpeta raíz del proyecto en Windows:

```powershell
py ejercicios\bloque02_archivos_texto\ejercicio02_registro_usuario
py ejercicios\bloque02_archivos_texto\ejercicio02_mostrar_usuarios
py ejercicios\bloque02_archivos_texto\ejercicio02_usuario_por_departamento.py
py ejercicios\bloque02_archivos_texto\ejercicio02_mini_logger
py ejercicios\bloque02_archivos_texto\ejercicio02_mini_logger_simple
```

Estos ejercicios no necesitan paquetes externos; `pathlib` viene incluido con Python.

### Mini-logger

El mini-logger practica cómo escribir mensajes con nivel en un archivo. No añade fecha ni hora.

## Buenas prácticas

- No subas `.venv/` ni `.env` a GitHub; asegúrate de incluirlos en `.gitignore`.
- No guardes contraseñas, claves ni otros datos privados en el repositorio.
- `requirements.txt` no contiene paquetes que instalar.
- Conserva los archivos originales en `datos/` y separa de ellos las salidas generadas en `resultados/`.