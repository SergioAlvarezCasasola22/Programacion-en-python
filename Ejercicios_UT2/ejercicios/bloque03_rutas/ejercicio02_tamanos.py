from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATOS_DIR = BASE_DIR / "datos"

if not DATOS_DIR.is_dir():
    print(f"No se encontró la carpeta {DATOS_DIR}.")
else:
    archivos = sorted(
        (ruta for ruta in DATOS_DIR.iterdir() if ruta.is_file()),
        key=lambda ruta: ruta.name.lower(),
    )

    if not archivos:
        print("No hay archivos cuyo tamaño mostrar.")
    else:
        for archivo in archivos:
            tamano_kb = archivo.stat().st_size / 1024
            print(f"{archivo.name}: {tamano_kb:.2f} KB")

        archivo_mayor = max(archivos, key=lambda ruta: ruta.stat().st_size)
        tamano_mayor_kb = archivo_mayor.stat().st_size / 1024
        print(
            f"El archivo más grande es {archivo_mayor.name} "
            f"({tamano_mayor_kb:.2f} KB)."
        )
