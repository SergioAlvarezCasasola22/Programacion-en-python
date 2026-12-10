import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_CSV = BASE_DIR / "datos" / "equipos.csv"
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
    """Lee los equipos del CSV y comprueba su cabecera."""
    # newline="" permite que csv gestione correctamente los saltos de línea.
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if lector.fieldnames != CAMPOS:
            raise ValueError("La cabecera del CSV no coincide con CAMPOS.")
        return list(lector)


def main() -> None:
    """Muestra equipos disponibles, caros y el valor total del inventario."""
    try:
        equipos = leer_equipos(RUTA_CSV)
    except FileNotFoundError as error:
        # FileNotFoundError indica que falta el archivo de inventario.
        print(f"No se encontró {RUTA_CSV}: {error}")
        return
    except ValueError as error:
        print(f"El CSV no tiene el formato esperado: {error}")
        return

    print("Equipos disponibles:")
    # La cabecera ocupa la línea 1; los registros empiezan en la línea 2.
    for numero, equipo in enumerate(equipos, start=2):
        try:
            if equipo["estado"] == "Disponible":
                print(f"{equipo['codigo']} - {equipo['dispositivo']} - {equipo['modelo']}")
        except (KeyError, TypeError):
            # KeyError señala una columna ausente; TypeError, una fila incompleta.
            print(f"Aviso línea {numero}: no se pudo leer el estado del equipo.")

    print("\nEquipos con precio superior a 500 €:")
    valor_total = 0.0
    for numero, equipo in enumerate(equipos, start=2):
        try:
            precio = float(equipo["precio"])
        except (ValueError, KeyError, TypeError):
            # ValueError: precio vacío o no numérico; KeyError: columna ausente;
            # TypeError: precio sin valor.
            print(f"Aviso línea {numero}: precio no válido; se omite del cálculo.")
            continue

        valor_total += precio
        if precio > 500:
            print(f"{equipo['codigo']} - {equipo['modelo']} - {precio:.2f} €")

    print(f"\nValor económico total: {valor_total:.2f} €")


if __name__ == '__main__':
    main()
