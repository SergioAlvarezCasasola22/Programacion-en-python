import json
from pathlib import Path

import requests


BASE_DIR = Path(__file__).resolve().parent.parent.parent
URL_API = "https://jsonplaceholder.typicode.com/users"
RUTA_REMOTOS = BASE_DIR / "datos" / "usuarios_remotos.json"
RUTA_RESPALDO = BASE_DIR / "datos" / "usuarios_respaldo.json"
USUARIOS_RESPALDO = [
    {
        "name": "Leanne Graham",
        "email": "leanne.graham@example.test",
        "address": {"city": "Gwenborough"},
    },
    {
        "name": "Ervin Howell",
        "email": "ervin.howell@example.test",
        "address": {"city": "Wisokyburgh"},
    },
    {
        "name": "Clementine Bauch",
        "email": "clementine.bauch@example.test",
        "address": {"city": "McKenziehaven"},
    },
    {
        "name": "Patricia Lebsack",
        "email": "patricia.lebsack@example.test",
        "address": {"city": "South Elvis"},
    },
]


def descargar_usuarios(url: str) -> list[dict]:
    """Descarga usuarios de la API y devuelve una lista de diccionarios."""
    try:
        # El timeout limita cuánto espera el programa si la API no responde.
        respuesta = requests.get(url, timeout=5)
        respuesta.raise_for_status()
        usuarios = respuesta.json()
        if not isinstance(usuarios, list) or not all(
            isinstance(usuario, dict) for usuario in usuarios
        ):
            raise ValueError("La API no devolvió una lista de usuarios.")
        return usuarios
    except requests.RequestException as error:
        # RequestException agrupa fallos de conexión, timeout y errores HTTP.
        print(f"No se pudo contactar con la API: {error}")
        return []


def cargar_respaldo(ruta: Path) -> list[dict]:
    """Carga el respaldo local y lo crea con datos de ejemplo si falta."""
    if not ruta.exists():
        with open(ruta, "w", encoding="utf-8") as archivo:
            # False conserva nombres con caracteres españoles sin escapes Unicode.
            json.dump(USUARIOS_RESPALDO, archivo, indent=4, ensure_ascii=False)

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            usuarios = json.load(archivo)
        if not isinstance(usuarios, list) or not all(
            isinstance(usuario, dict) for usuario in usuarios
        ):
            raise ValueError("El respaldo debe ser una lista de usuarios.")
        return usuarios
    except FileNotFoundError as error:
        # FileNotFoundError puede indicar que el respaldo se borró durante la lectura.
        print(f"No se encontró el respaldo local: {error}")
    except json.JSONDecodeError as error:
        # JSONDecodeError avisa de sintaxis dañada y evita ocultar el problema.
        print(f"El respaldo contiene JSON mal formado: {error}")
    except ValueError as error:
        # ValueError indica que el JSON existe pero su estructura no es la esperada.
        print(f"El respaldo no tiene un formato válido: {error}")
    return []


def mostrar_usuarios(usuarios: list[dict]) -> None:
    """Muestra nombre, correo y ciudad de cada usuario."""
    for numero, usuario in enumerate(usuarios, start=1):
        try:
            ciudad = usuario["address"]["city"]
            print(f"{numero}. {usuario['name']} | {usuario['email']} | {ciudad}")
        except KeyError as error:
            # KeyError indica que faltan campos requeridos en un registro recibido.
            print(f"Se omite el usuario {numero}: falta el campo {error}.")
        except TypeError as error:
            # TypeError indica que un objeto anidado, como address, no tiene el formato esperado.
            print(f"Se omite el usuario {numero}: estructura no válida ({error}).")


def main() -> None:
    """Descarga usuarios, guarda la respuesta y muestra datos de la API o respaldo."""
    RUTA_RESPALDO.parent.mkdir(exist_ok=True)
    respaldo = cargar_respaldo(RUTA_RESPALDO)

    try:
        usuarios = descargar_usuarios(URL_API)
    except ValueError as error:
        # ValueError indica una respuesta JSON válida sintácticamente pero inesperada.
        print(f"Respuesta de la API no válida: {error}")
        usuarios = []

    if usuarios:
        try:
            with open(RUTA_REMOTOS, "w", encoding="utf-8") as archivo:
                # False conserva directamente ñ y tildes en la descarga guardada.
                json.dump(usuarios, archivo, indent=4, ensure_ascii=False)
            print(f"Descarga guardada en {RUTA_REMOTOS}.")
        except (FileNotFoundError, OSError) as error:
            print(f"No se pudo guardar la descarga: {error}")
    else:
        print("La API no está disponible; se están usando los usuarios de respaldo.")
        usuarios = respaldo

    if usuarios:
        mostrar_usuarios(usuarios)
    else:
        print("No hay usuarios válidos para mostrar.")


if __name__ == "__main__":
    main()
