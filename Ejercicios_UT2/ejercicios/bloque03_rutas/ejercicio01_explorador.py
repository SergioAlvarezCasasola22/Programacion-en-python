from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATOS_DIR = BASE_DIR / "datos"

DATOS_DIR.mkdir(parents=True, exist_ok=True)
archivos = sorted(
    (ruta for ruta in DATOS_DIR.iterdir() if ruta.is_file()),
    key=lambda ruta: ruta.name.lower(),
)

print(f"Archivos de {DATOS_DIR}:")
if not archivos:
    print("No hay archivos.")
else:
    for archivo in archivos:
        extension = archivo.suffix or "(sin extensión)"
        print(f"{archivo.name} - extensión: {extension}")

print(f"Total de archivos: {len(archivos)}")
