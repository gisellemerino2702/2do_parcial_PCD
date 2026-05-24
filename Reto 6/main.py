import re
import sys
from typing import Dict
from datetime import datetime

DEPARTAMENTOS_VALIDOS = ['VEN', 'ADM', 'TEC', 'LOG', 'RHH']
SERIES_VALIDAS = ['A', 'B', 'C', 'D', 'E']


def validar_producto(codigo: str) -> Dict:
    resultado = {
        "valido": False,
        "categoria": None,
        "numero": None,
        "pais": None,
    }

    patron = r'^([A-Z]{3})-(\d{4})-([A-Z]{2})$'
    match = re.match(patron, codigo)

    if match:
        resultado["valido"] = True
        resultado["categoria"] = match.group(1)
        resultado["numero"] = match.group(2)
        resultado["pais"] = match.group(3)

    return resultado


def validar_envio(codigo: str) -> Dict:
    resultado = {
        "valido": False,
        "fecha": None,
        "secuencial": None
    }

    patron = r'^ENV-(202[0-9]|2030)-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])-(\d{6})$'
    match = re.match(patron, codigo)

    if match:
        anio, mes, dia, sec = match.groups()

        try:
            datetime(int(anio), int(mes), int(dia))
        except ValueError:
            return resultado

        resultado["valido"] = True
        resultado["fecha"] = f"{anio}-{mes}-{dia}"
        resultado["secuencial"] = sec

    return resultado


def validar_empleado(codigo: str) -> Dict:
    resultado = {
        "valido": False,
        "departamento": None,
        "numero": None
    }

    patron = r'^EMP-([A-Z]{3})-([1-9]\d{3})$'
    match = re.match(patron, codigo)

    if match:
        depto, num = match.groups()

        if depto in DEPARTAMENTOS_VALIDOS:
            resultado["valido"] = True
            resultado["departamento"] = depto
            resultado["numero"] = num

    return resultado


def validar_factura(codigo: str) -> Dict:
    resultado = {
        "valido": False,
        "serie": None,
        "numero": None
    }

    patron = r'^FAC-([A-E])-(\d{6})$'
    match = re.match(patron, codigo)

    if match:
        serie, num = match.groups()

        if serie in SERIES_VALIDAS:
            resultado["valido"] = True
            resultado["serie"] = serie
            resultado["numero"] = num

    return resultado


def validar_codigo(codigo: str) -> Dict:
    resultado = {
        "codigo": codigo,
        "tipo": "desconocido",
        "valido": False,
        "detalles": {}
    }

    # PRODUCTO
    if re.match(r'^[A-Za-z]{3}-\d{4}-[A-Za-z]{2}$', codigo):
        resultado["tipo"] = "producto"
        res = validar_producto(codigo)

    # ENVIO
    elif re.match(r'^ENV-\d{4}-\d{2}-\d{2}-\d{6}$', codigo):
        resultado["tipo"] = "envio"
        res = validar_envio(codigo)

    # EMPLEADO
    elif re.match(r'^EMP-[A-Za-z]{3}-\d{4}$', codigo):
        resultado["tipo"] = "empleado"
        res = validar_empleado(codigo)

    # FACTURA
    elif re.match(r'^FAC-[A-Za-z]-\d{6}$', codigo):
        resultado["tipo"] = "factura"
        res = validar_factura(codigo)

    else:
        res = {"valido": False}

    resultado["valido"] = res["valido"]

    if res["valido"]:
        detalles = res.copy()
        detalles.pop("valido")
        resultado["detalles"] = detalles

    return resultado


def main():
    print("codigo,tipo,valido")

    for linea in sys.stdin:
        codigo = linea.strip()

        # Ignorar líneas vacías
        if not codigo:
            continue

        resultado = validar_codigo(codigo)

        estado = "VALIDO" if resultado["valido"] else "INVALIDO"

        print(f"{codigo},{resultado['tipo']},{estado}")


if __name__ == "__main__":
    main()