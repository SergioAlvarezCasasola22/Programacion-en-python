from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATOS_DIR = BASE_DIR / "datos"

if not DATOS_DIR.is_dir():
    print(f"No se encontró la carpeta {DATOS_DIR}.")
else:
    extension = input("Introduce una extensión (.csv o .json): ").strip().lower()
    if not extension.startswith("."):
        extension = f".{extension}"

    if extension not in {".csv", ".json"}:
        print("Extensión no válida. Escribe .csv o .json.")
    else:
        archivos = sorted(
            (
                ruta
                for ruta in DATOS_DIR.glob(f"*{extension}")
                if ruta.is_file()
            ),
            key=lambda ruta: ruta.name.lower(),
        )

        if archivos:
            print(f"Archivos {extension} encontrados:")
            for archivo in archivos:
                print(archivo.name)
        else:
            print(f"No hay archivos con la extensión {extension} en {DATOS_DIR}.")
