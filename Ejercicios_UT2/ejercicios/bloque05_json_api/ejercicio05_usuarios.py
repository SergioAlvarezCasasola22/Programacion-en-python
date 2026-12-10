import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_USUARIOS = BASE_DIR / "datos" / "usuarios.json"
USUARIOS_INICIALES = [
    {
        "nombre": "Lucía Pérez",
        "departamento": "Ventas",
        "correo": "lucia.perez@empresa.local",
        "activo": True,
    },
    {
        "nombre": "Carlos Ruiz",
        "departamento": "Sistemas",
        "correo": "carlos.ruiz@empresa.local",
        "activo": True,
    },
    {
        "nombre": "Ana Martín",
        "departamento": "Administración",
        "correo": "ana.martin@empresa.local",
        "activo": False,
    },
    {
        "nombre": "David López",
        "departamento": "Dirección",
        "correo": "david.lopez@empresa.local",
        "activo": True,
    },
]


def cargar_usuarios(ruta: Path) -> list[dict]:
    """Carga los usuarios desde un archivo JSON."""
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if not isinstance(datos, dict):
            raise ValueError("El contenido principal debe ser un objeto JSON.")
        usuarios = datos["usuarios"]
        if not isinstance(usuarios, list) or not all(
            isinstance(usuario, dict) for usuario in usuarios
        ):
            raise ValueError("La clave 'usuarios' debe contener una lista de objetos.")
        for usuario in usuarios:
            if (
                not isinstance(usuario.get("nombre"), str)
                or not isinstance(usuario.get("departamento"), str)
                or not isinstance(usuario.get("correo"), str)
                or not isinstance(usuario.get("activo"), bool)
            ):
                raise ValueError("Un usuario no tiene los campos y tipos esperados.")
        return usuarios
    except FileNotFoundError:
        # La primera ejecución aún no tiene archivo: se empieza con una lista vacía.
        return []
    except json.JSONDecodeError as error:
        # Un JSON inválido se avisa; no se intenta repararlo ni se reemplaza aquí.
        print(f"JSON mal formado en {ruta}: {error}")
        return []
    except KeyError as error:
        # KeyError indica que falta la clave contenedora esperada.
        print(f"Falta una clave en el archivo de usuarios: {error}")
        return []
    except ValueError as error:
        # ValueError indica que la estructura leída no cumple el formato esperado.
        print(f"Formato de usuarios no válido: {error}")
        return []


def guardar_usuarios(ruta: Path, usuarios: list[dict]) -> None:
    """Guarda la lista de usuarios dentro del objeto JSON esperado."""
    if ruta.exists():
        # Se valida el archivo antes de abrirlo con "w", que borraría su contenido.
        with open(ruta, "r", encoding="utf-8") as archivo:
            datos_actuales = json.load(archivo)
        if not isinstance(datos_actuales, dict) or not isinstance(
            datos_actuales.get("usuarios"), list
        ):
            raise ValueError("El archivo existente no tiene la estructura esperada.")
        if not all(isinstance(usuario, dict) for usuario in datos_actuales["usuarios"]):
            raise ValueError("La lista existente contiene usuarios no válidos.")

    with open(ruta, "w", encoding="utf-8") as archivo:
        # False conserva directamente ñ, tildes y el símbolo € en el archivo.
        json.dump({"usuarios": usuarios}, archivo, indent=4, ensure_ascii=False)


def pedir_usuario() -> dict:
    """Pide por teclado los datos de un usuario nuevo."""
    nombre = input("Nombre: ").strip()
    departamento = input("Departamento: ").strip()
    correo = input("Correo: ").strip()

    while True:
        respuesta = input("¿Está activo? (s/n): ").strip().lower()
        if respuesta in {"s", "n"}:
            break
        print("Respuesta no válida; escribe 's' o 'n'.")

    if not nombre or not departamento or not correo:
        raise ValueError("Nombre, departamento y correo no pueden estar vacíos.")

    return {
        "nombre": nombre,
        "departamento": departamento,
        "correo": correo,
        "activo": respuesta == "s",
    }


def main() -> None:
    """Muestra usuarios activos y añade un usuario nuevo."""
    RUTA_USUARIOS.parent.mkdir(exist_ok=True)
    if not RUTA_USUARIOS.exists():
        guardar_usuarios(RUTA_USUARIOS, USUARIOS_INICIALES)

    usuarios = cargar_usuarios(RUTA_USUARIOS)
    print("Usuarios activos:")
    for usuario in usuarios:
        try:
            if usuario["activo"]:
                print(
                    f"- {usuario['nombre']} ({usuario['departamento']}) "
                    f"<{usuario['correo']}>"
                )
        except KeyError as error:
            # KeyError indica que un usuario no contiene uno de los campos requeridos.
            print(f"Se omite un usuario incompleto: falta {error}.")

    try:
        usuario_nuevo = pedir_usuario()
        # Primero se carga el contenido; se modifica la lista en memoria y luego se guarda.
        usuarios.append(usuario_nuevo)
        guardar_usuarios(RUTA_USUARIOS, usuarios)
        usuarios_guardados = cargar_usuarios(RUTA_USUARIOS)
        print(f"JSON válido. Ahora hay {len(usuarios_guardados)} usuarios.")
    except (
        FileNotFoundError,
        json.JSONDecodeError,
        KeyError,
        OSError,
        ValueError,
    ) as error:
        # Captura fallos concretos de archivo o formato y permite corregirlos sin perder datos.
        print(f"No se pudo completar la operación: {error}")


if __name__ == "__main__":
    main()
