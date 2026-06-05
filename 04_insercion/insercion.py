"""
Ejercicio 4: Inserción en Listas
Inserción al inicio, final, en posición n y en lista ordenada.
"""


def insertar_al_inicio(lista: list, valor) -> list:
    """Retorna una nueva lista con el valor insertado al inicio."""
    return [valor] + lista


def insertar_al_final(lista: list, valor) -> list:
    """Retorna una nueva lista con el valor insertado al final."""
    return lista + [valor]


def insertar_en_posicion(lista: list, valor, posicion: int) -> list:
    """
    Inserta un valor en la posición indicada.

    - Si la posición es negativa, cuenta desde el final.
    - Si la posición excede el largo, inserta al final.
    """
    nueva_lista = lista.copy()

    if posicion < 0:
        posicion = max(0, len(nueva_lista) + posicion)

    if posicion > len(nueva_lista):
        posicion = len(nueva_lista)

    nueva_lista.insert(posicion, valor)
    return nueva_lista


def insertar_ordenado(lista: list, valor) -> list:
    """
    Inserta un valor en una lista ordenada de forma ascendente,
    manteniendo el orden.
    """
    resultado = lista.copy()
    i = 0

    while i < len(resultado) and resultado[i] < valor:
        i += 1

    resultado.insert(i, valor)
    return resultado


def insertar_varios(lista: list, valores: list, posicion: int) -> list:
    """
    Inserta múltiples valores en la posición indicada.
    """
    nueva_lista = lista.copy()

    if posicion < 0:
        posicion = max(0, len(nueva_lista) + posicion)

    if posicion > len(nueva_lista):
        posicion = len(nueva_lista)

    return nueva_lista[:posicion] + valores + nueva_lista[posicion:]