import csv
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_CSV = BASE_DIR / "datos" / "equipos.csv"
RUTA_JSON = BASE_DIR / "datos" / "inventario.json"
CAMPOS = [
    "codigo",
    "dispositivo",
    "marca",
    "modelo",
    "ram",
    "precio",
    "departamento",
    "estado",
]


def convertir_equipos(ruta_csv: Path) -> tuple[list[dict], int]:
    """Convierte las filas válidas del CSV y cuenta las que se omiten."""
    equipos = []
    omitidos = 0

    with open(ruta_csv, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if lector.fieldnames != CAMPOS:
            raise ValueError("La cabecera del CSV no coincide con los campos esperados.")

        for numero, fila in enumerate(lector, start=2):
            try:
                equipo = dict(fila)
                equipo["ram"] = int(fila["ram"])
                equipo["precio"] = float(fila["precio"])
            except (KeyError, TypeError, ValueError) as error:
                # KeyError: falta una columna; TypeError/ValueError: valor no convertible.
                print(f"Aviso línea {numero}: fila omitida ({error}).")
                omitidos += 1
                continue
            equipos.append(equipo)

    return equipos, omitidos


def guardar_inventario(ruta: Path, equipos: list[dict]) -> None:
    """Escribe el inventario convertido en formato JSON."""
    with open(ruta, "w", encoding="utf-8") as archivo:
        # False conserva directamente ñ, tildes y el símbolo € en el archivo.
        json.dump({"equipos": equipos}, archivo, indent=4, ensure_ascii=False)


def main() -> None:
    """Convierte equipos.csv a inventario.json y resume el resultado."""
    try:
        equipos, omitidos = convertir_equipos(RUTA_CSV)
        guardar_inventario(RUTA_JSON, equipos)
        print(f"Equipos convertidos: {len(equipos)}.")
        print(f"Filas omitidas: {omitidos}.")
        print(f"Inventario guardado en {RUTA_JSON}.")
    except FileNotFoundError as error:
        # FileNotFoundError indica que no se encuentra el CSV de entrada.
        print(f"No se encontró el archivo de entrada: {error}")
    except ValueError as error:
        # ValueError señala una cabecera incompatible antes de procesar las filas.
        print(f"No se pudo convertir el CSV: {error}")


if __name__ == "__main__":
    main()
