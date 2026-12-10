import shutil
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RESULTADOS_DIR = BASE_DIR / "resultados"
EXTENSIONES = {
    ".csv": "csv",
    ".json": "json",
    ".txt": "txt",
}


def organizar_por_extension(origen: Path) -> None:
    if not origen.is_dir():
        print(f"La carpeta de origen no existe o no es una carpeta: {origen}")
        return

    carpetas_destino = {
        extension: RESULTADOS_DIR / nombre
        for extension, nombre in EXTENSIONES.items()
    }
    for carpeta in carpetas_destino.values():
        carpeta.mkdir(parents=True, exist_ok=True)

    copiados = 0
    repetidos = 0
    archivos = sorted(
        (ruta for ruta in origen.iterdir() if ruta.is_file()),
        key=lambda ruta: ruta.name.lower(),
    )

    for archivo in archivos:
        carpeta_destino = carpetas_destino.get(archivo.suffix.lower())
        if carpeta_destino is None:
            continue

        destino = carpeta_destino / archivo.name
        if destino.exists():
            print(f"Ya existe; no se sobrescribe: {destino}")
            repetidos += 1
            continue

        shutil.copy2(archivo, destino)
        print(f"Copiado: {archivo.name} -> {destino}")
        copiados += 1

    print(f"Archivos copiados: {copiados}")
    if repetidos:
        print(f"Archivos omitidos por existir ya en destino: {repetidos}")


if __name__ == "__main__":
    organizar_por_extension(BASE_DIR / "datos")
