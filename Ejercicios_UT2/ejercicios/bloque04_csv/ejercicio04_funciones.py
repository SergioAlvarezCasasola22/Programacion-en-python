import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_PRUEBA = BASE_DIR / "datos" / "equipos_prueba.csv"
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


def leer_equipos(ruta: Path) -> list[dict]:
    """Lee el CSV y devuelve sus filas como diccionarios."""
    # newline="" evita que csv añada o interprete saltos de línea extra.
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if lector.fieldnames != CAMPOS:
            raise ValueError("La cabecera del CSV no coincide con CAMPOS.")
        return list(lector)


def equipos_caros(equipos: list[dict], limite: float) -> list[dict]:
    """Devuelve equipos por encima del límite y avisa de precios inválidos."""
    resultado = []
    for numero, equipo in enumerate(equipos, start=2):
        # La primera línea del CSV es la cabecera; los datos empiezan en la 2.
        try:
            precio = float(equipo["precio"])
        except (ValueError, KeyError, TypeError):
            # ValueError: texto no numérico; KeyError: falta la columna;
            # TypeError: el valor está vacío (None).
            print(f"Aviso línea {numero}: precio no válido; se omite.")
            continue

        if precio > limite:
            resultado.append(equipo)
    return resultado


def buscar_por_codigo(equipos: list[dict], codigo: str) -> dict | None:
    """Busca un equipo por código sin distinguir mayúsculas."""
    codigo_buscado = codigo.strip().upper()
    for numero, equipo in enumerate(equipos, start=2):
        try:
            codigo_texto = equipo["codigo"]
            if not isinstance(codigo_texto, str):
                raise TypeError("El código no es texto.")
            codigo_equipo = codigo_texto.strip().upper()
        except (KeyError, TypeError):
            # KeyError: falta la columna código; TypeError: la celda está vacía.
            print(f"Aviso línea {numero}: código no válido.")
            continue
        if codigo_equipo == codigo_buscado:
            return equipo
    return None


def main() -> None:
    """Demuestra el filtrado defensivo y la búsqueda por código."""
    try:
        equipos = leer_equipos(RUTA_PRUEBA)
    except FileNotFoundError as error:
        # FileNotFoundError indica que falta el CSV de prueba solicitado.
        print(f"No se encontró {RUTA_PRUEBA}: {error}")
        return
    except ValueError as error:
        print(f"El CSV no tiene el formato esperado: {error}")
        return

    print("Equipos con precio superior a 500 €:")
    for equipo in equipos_caros(equipos, 500):
        print(f"{equipo['codigo']} - {equipo['modelo']} - {equipo['precio']} €")

    codigo = input("\nIntroduce el código que quieres buscar: ").strip()
    equipo = buscar_por_codigo(equipos, codigo)
    if equipo is None:
        print(f"No existe un equipo con el código {codigo}.")
        return

    print("Datos del equipo:")
    for campo in CAMPOS:
        print(f"{campo}: {equipo[campo]}")


if __name__ == '__main__':
    main()
