import csv
from pathlib import Path

from ejercicio04_funciones import CAMPOS


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_CSV = BASE_DIR / "datos" / "equipos.csv"


def leer_codigos(ruta: Path) -> set[str]:
    """Lee los códigos existentes para impedir duplicados."""
    if not ruta.exists() or ruta.stat().st_size == 0:
        return set()

    # newline="" permite que csv gestione correctamente los saltos de línea.
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if lector.fieldnames != CAMPOS:
            raise ValueError("La cabecera del CSV no coincide con CAMPOS.")
        codigos = set()
        for equipo in lector:
            codigo = equipo["codigo"]
            if not isinstance(codigo, str):
                raise TypeError("Hay una fila sin código.")
            codigos.add(codigo.strip().upper())
        return codigos


def pedir_texto(etiqueta: str) -> str:
    """Pide un texto obligatorio y repite si está vacío."""
    while True:
        valor = input(f"{etiqueta}: ").strip()
        if valor:
            return valor
        print("El dato no puede estar vacío.")


def crear_equipo_interactivo(ruta: Path) -> dict:
    """Pide los datos del equipo y valida código y precio."""
    codigos = leer_codigos(ruta)
    while True:
        codigo = pedir_texto("Código").upper()
        if codigo not in codigos:
            break
        print(f"El código {codigo} ya existe; introduce otro.")

    equipo = {
        "codigo": codigo,
        "dispositivo": pedir_texto("Dispositivo"),
        "marca": pedir_texto("Marca"),
        "modelo": pedir_texto("Modelo"),
        "ram": pedir_texto("RAM"),
    }

    while True:
        precio_texto = input("Precio (€): ").strip()
        try:
            precio = float(precio_texto.replace(",", "."))
        except ValueError:
            # ValueError indica que el precio no se puede convertir a número.
            print("El precio debe ser numérico; vuelve a intentarlo.")
            continue
        equipo["precio"] = f"{precio:.2f}"
        break

    equipo["departamento"] = pedir_texto("Departamento")
    equipo["estado"] = pedir_texto("Estado")
    return equipo


def anadir_equipo(ruta: Path, equipo: dict) -> None:
    """Añade un equipo al final del CSV sin borrar las filas anteriores."""
    es_nuevo = not ruta.exists() or ruta.stat().st_size == 0
    necesita_salto = False
    if not es_nuevo:
        with open(ruta, "r", encoding="utf-8", newline="") as archivo:
            contenido = archivo.read()
        necesita_salto = not contenido.endswith("\n")

    # El modo "a" conserva el inventario existente y escribe al final.
    with open(ruta, "a", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        if es_nuevo:
            escritor.writeheader()
        elif necesita_salto:
            archivo.write("\n")
        # newline="" permite que csv escriba los saltos sin duplicarlos en Windows.
        escritor.writerow(equipo)


def main() -> None:
    """Solicita un equipo y lo añade al inventario."""
    try:
        equipo = crear_equipo_interactivo(RUTA_CSV)
        anadir_equipo(RUTA_CSV, equipo)
    except FileNotFoundError as error:
        # FileNotFoundError suele indicar que no existe la carpeta datos/.
        print(f"No se pudo abrir el CSV: {error}")
        return
    except ValueError as error:
        print(f"No se pudo añadir el equipo: {error}")
        return
    except (KeyError, TypeError) as error:
        # KeyError señala una columna ausente; TypeError, una fila incompleta.
        print(f"El CSV contiene una fila o columna no válida: {error}")
        return

    print(f"Equipo {equipo['codigo']} añadido correctamente.")


if __name__ == '__main__':
    main()
