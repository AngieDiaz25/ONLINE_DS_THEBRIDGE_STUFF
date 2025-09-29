utils.py

import numpy as np
import random

def crear_tablero(tamaño=10):
    return np.full((tamaño, tamaño), "_")

def mostrar_tablero(tablero, ocultar_barcos=False):
    print("   " + " ".join(str(i) for i in range(tablero.shape[1])))
    for i, fila in enumerate(tablero):
        fila_str = []
        for celda in fila:
            if ocultar_barcos and celda == "O":
                fila_str.append("_")
            else:
                fila_str.append(celda)
        print(f"{i:2} " + " ".join(fila_str))
    print()

def crear_barco(eslora, tamaño=10):
    if random.choice(["H", "V"]) == "H":
        fila = random.randint(0, tamaño - 1)
        col = random.randint(0, tamaño - eslora)
        return [(fila, col + i) for i in range(eslora)]
    else:
        fila = random.randint(0, tamaño - eslora)
        col = random.randint(0, tamaño - 1)
        return [(fila + i, col) for i in range(eslora)]

def es_valido(barco, tablero):
    for (f, c) in barco:
        if f < 0 or f >= tablero.shape[0] or c < 0 or c >= tablero.shape[1]:
            return False
        if tablero[f, c] != "_":
            return False
    return True

def colocar_barco(barco, tablero):
    for (f, c) in barco:
        tablero[f, c] = "O"

def colocar_barcos(tablero):
    for eslora in [2, 2, 2, 3, 3, 4]:
        colocado = False
        while not colocado:
            barco = crear_barco(eslora, tablero.shape[0])
            if es_valido(barco, tablero):
                colocar_barco(barco, tablero)
                colocado = True

def disparar(casilla, tablero):
    f, c = casilla
    if tablero[f, c] == "O":
        tablero[f, c] = "X"
        print(f"Disparo en {casilla} → TOCADO!")
    elif tablero[f, c] == "_":
        tablero[f, c] = "A"
        print(f"Disparo en {casilla} → Agua.")
    else:
        print(f"Ya habías disparado en {casilla}.")

def disparo_aleatorio(tablero):
    libres = [(i, j) for i in range(tablero.shape[0]) for j in range(tablero.shape[1])
              if tablero[i, j] not in ["X", "A"]]
    return random.choice(libres)

def verificar_victoria(tablero):
    return not np.any(tablero == "O")
