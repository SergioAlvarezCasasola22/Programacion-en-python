from pathlib import Path

ARCHIVO_USUARIOS = Path(__file__).resolve().parent.parent.parent / "datos" / "usuarios.txt"
usuarios_por_departamento = {}
try:
    with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as archivo:
        for numero, linea in enumerate(archivo, start=1):
            if not linea.strip(): continue
            partes = [parte.strip() for parte in linea.split(";", maxsplit=1)]
            if len(partes) != 2 or not all(partes):
                print(f"Línea {numero} ignorada: se esperaba 'nombre; departamento'.")
                continue
            usuarios_por_departamento.setdefault(partes[1], []).append(partes[0])
except FileNotFoundError:
    print("No se encontró el archivo datos/usuarios.txt.")
else:
    if not usuarios_por_departamento: print("No hay usuarios registrados.")
    for departamento, nombres in usuarios_por_departamento.items():
        print(f"{departamento}: {', '.join(nombres)}")
