import csv
from pathlib import Path

from ejercicio04_escritura import anadir_equipo, crear_equipo_interactivo
from ejercicio04_funciones import (
    CAMPOS,
    buscar_por_codigo,
    leer_equipos,
)


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_CSV = BASE_DIR / "datos" / "equipos.csv"


def mostrar_equipo(equipo: dict) -> None:
    """Muestra todos los campos de un equipo."""
    for campo in CAMPOS:
        print(f"{campo}: {equipo[campo]}")


def reescribir_equipos(ruta: Path, equipos: list[dict]) -> None:
    """Reescribe el CSV completo con la lista actualizada."""
    # El modo "w" reemplaza el archivo; aquí se usa tras cargar todos los datos.
    # newline="" evita líneas vacías extra al escribir CSV en Windows.
    with open(ruta, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(equipos)


def main() -> None:
    """Ejecuta el menú para consultar y modificar el inventario."""
    while True:
        print("\n1. Listar equipos")
        print("2. Buscar por código")
        print("3. Añadir equipo")
        print("4. Dar de baja")
        print("5. Salir")
        opcion = input("Elige una opción (1-5): ").strip()

        if opcion == "5":
            print("Hasta luego.")
            return
        if opcion not in {"1", "2", "3", "4"}:
            print("Opción no válida; elige un número del 1 al 5.")
            continue

        try:
            if opcion == "1":
                equipos = leer_equipos(RUTA_CSV)
                for equipo in equipos:
                    print()
                    mostrar_equipo(equipo)
            elif opcion == "2":
                equipos = leer_equipos(RUTA_CSV)
                codigo = input("Código que buscas: ").strip()
                equipo = buscar_por_codigo(equipos, codigo)
                if equipo is None:
                    print(f"No existe un equipo con el código {codigo}.")
                else:
                    mostrar_equipo(equipo)
            elif opcion == "3":
                equipo = crear_equipo_interactivo(RUTA_CSV)
                anadir_equipo(RUTA_CSV, equipo)
                print(f"Equipo {equipo['codigo']} añadido.")
            else:
                equipos = leer_equipos(RUTA_CSV)
                codigo = input("Código del equipo que darás de baja: ").strip()
                equipo = buscar_por_codigo(equipos, codigo)
                if equipo is None:
                    print(f"No existe un equipo con el código {codigo}.")
                    continue
                equipo["estado"] = "Baja"
                reescribir_equipos(RUTA_CSV, equipos)
                print(f"Equipo {codigo.upper()} actualizado a estado Baja.")
        except FileNotFoundError as error:
            # FileNotFoundError indica que falta el CSV o la carpeta de datos.
            print(f"No se pudo acceder al inventario: {error}")
        except ValueError as error:
            print(f"El inventario no tiene el formato esperado: {error}")
        except (KeyError, TypeError) as error:
            # KeyError señala una columna ausente; TypeError, una fila incompleta.
            print(f"No se pudo procesar una fila del inventario: {error}")


if __name__ == '__main__':
    main()
