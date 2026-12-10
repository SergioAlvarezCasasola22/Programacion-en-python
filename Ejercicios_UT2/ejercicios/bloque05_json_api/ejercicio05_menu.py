import json
from pathlib import Path

from ejercicio05_api import (
    URL_API,
    cargar_respaldo,
    descargar_usuarios,
)
from ejercicio05_usuarios import (
    RUTA_USUARIOS,
    USUARIOS_INICIALES,
    cargar_usuarios,
    guardar_usuarios,
)


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RUTA_RESPALDO = BASE_DIR / "datos" / "usuarios_respaldo.json"


def normalizar_correo(correo: str) -> str:
    """Quita espacios y normaliza mayúsculas para comparar correos."""
    return correo.strip().casefold()


def listar_usuarios(usuarios: list[dict]) -> None:
    """Muestra los datos de los usuarios guardados."""
    if not usuarios:
        print("No hay usuarios guardados.")
        return

    for numero, usuario in enumerate(usuarios, start=1):
        try:
            estado = "activo" if usuario["activo"] else "inactivo"
            print(
                f"{numero}. {usuario['nombre']} | {usuario['departamento']} | "
                f"{usuario['correo']} | {estado}"
            )
        except KeyError as error:
            # KeyError indica que el registro no contiene uno de los campos esperados.
            print(f"Se omite un usuario incompleto: falta {error}.")


def anadir_usuario(usuarios: list[dict]) -> bool:
    """Pide un usuario nuevo y lo añade si su correo no está repetido."""
    nombre = input("Nombre: ").strip()
    departamento = input("Departamento: ").strip()
    correo = input("Correo: ").strip()
    if not nombre or not departamento or not correo:
        print("Nombre, departamento y correo no pueden estar vacíos.")
        return False

    correo_normalizado = normalizar_correo(correo)
    for usuario in usuarios:
        try:
            correo_actual = usuario["correo"]
            if not isinstance(correo_actual, str):
                raise ValueError("el correo almacenado no es texto")
            if normalizar_correo(correo_actual) == correo_normalizado:
                print("Ya existe un usuario con ese correo.")
                return False
        except (KeyError, ValueError) as error:
            # KeyError/ValueError señalan un registro sin correo de texto utilizable.
            print(f"No se puede comprobar un usuario existente: {error}.")

    usuarios.append(
        {
            "nombre": nombre,
            "departamento": departamento,
            "correo": correo,
            "activo": True,
        }
    )
    return True


def desactivar_usuario(usuarios: list[dict]) -> bool:
    """Desactiva el usuario que coincida con el correo indicado."""
    correo_buscado = normalizar_correo(input("Correo que quieres desactivar: "))
    for usuario in usuarios:
        try:
            correo_actual = usuario["correo"]
            if not isinstance(correo_actual, str):
                raise ValueError("el correo almacenado no es texto")
            if normalizar_correo(correo_actual) == correo_buscado:
                usuario["activo"] = False
                print(f"Usuario {usuario['correo']} desactivado.")
                return True
        except (KeyError, ValueError) as error:
            # KeyError/ValueError señalan un registro sin correo de texto utilizable.
            print(f"No se puede comprobar un usuario existente: {error}.")

    print("No existe ningún usuario con ese correo.")
    return False


def importar_usuarios(usuarios: list[dict]) -> int:
    """Importa usuarios de la API o del respaldo, evitando correos duplicados."""
    try:
        usuarios_api = descargar_usuarios(URL_API)
    except ValueError as error:
        # ValueError señala una respuesta que no tiene la estructura esperada.
        print(f"Respuesta de la API no válida: {error}")
        usuarios_api = []

    if not usuarios_api:
        print("No hay respuesta de la API; se importará desde el respaldo local.")
        usuarios_api = cargar_respaldo(RUTA_RESPALDO)

    correos_existentes = set()
    for usuario in usuarios:
        try:
            correo_local = usuario["correo"]
            if not isinstance(correo_local, str):
                raise ValueError("el correo almacenado no es texto")
            correos_existentes.add(normalizar_correo(correo_local))
        except (KeyError, ValueError) as error:
            # KeyError/ValueError identifican un registro local incompleto.
            print(f"No se puede revisar un usuario local: {error}.")

    anadidos = 0
    for usuario_api in usuarios_api:
        try:
            nombre = usuario_api["name"]
            correo = usuario_api["email"]
            if not isinstance(nombre, str) or not isinstance(correo, str):
                raise ValueError("nombre o correo no son texto")
            correo_normalizado = normalizar_correo(correo)
            if not nombre.strip() or not correo_normalizado:
                raise ValueError("nombre o correo están vacíos")
            if correo_normalizado in correos_existentes:
                print(f"Se omite el correo duplicado: {correo}.")
                continue

            usuarios.append(
                {
                    "nombre": nombre,
                    "departamento": "Sin asignar",
                    "correo": correo.strip(),
                    "activo": True,
                }
            )
            correos_existentes.add(correo_normalizado)
            anadidos += 1
        except KeyError as error:
            # KeyError identifica una respuesta sin name o email.
            print(f"Se omite un usuario de API incompleto: falta {error}.")
        except ValueError as error:
            # ValueError indica datos de API vacíos o con tipos incompatibles.
            print(f"Se omite un usuario de API no válido: {error}.")

    return anadidos


def main() -> None:
    """Ejecuta el menú interactivo para gestionar usuarios."""
    RUTA_USUARIOS.parent.mkdir(exist_ok=True)
    if not RUTA_USUARIOS.exists():
        guardar_usuarios(RUTA_USUARIOS, USUARIOS_INICIALES)

    while True:
        print("\n1. Consultar usuarios")
        print("2. Añadir usuario")
        print("3. Desactivar usuario")
        print("4. Importar usuarios desde la API")
        print("5. Salir")
        opcion = input("Elige una opción (1-5): ").strip()

        if opcion == "5":
            print("Hasta luego.")
            return
        if opcion not in {"1", "2", "3", "4"}:
            print("Opción no válida; elige un número del 1 al 5.")
            continue

        usuarios = cargar_usuarios(RUTA_USUARIOS)

        try:
            cambio = False
            if opcion == "1":
                listar_usuarios(usuarios)
            elif opcion == "2":
                cambio = anadir_usuario(usuarios)
            elif opcion == "3":
                cambio = desactivar_usuario(usuarios)
            else:
                cantidad = importar_usuarios(usuarios)
                cambio = cantidad > 0
                print(f"Usuarios importados: {cantidad}.")

            if cambio:
                # La lista cargada se modifica primero; el guardado valida antes de truncar.
                guardar_usuarios(RUTA_USUARIOS, usuarios)
                print("Cambios guardados.")
        except (
            FileNotFoundError,
            json.JSONDecodeError,
            KeyError,
            OSError,
            ValueError,
        ) as error:
            # Se muestran los errores concretos sin dejar que termine el menú.
            print(f"No se pudo completar la opción: {error}")


if __name__ == "__main__":
    main()
