# main.py

from utils import (
    crear_tablero,
    colocar_barcos,
    disparar,
    disparo_aleatorio,
    verificar_victoria,
    mostrar_tablero)

def juego():
    tablero_jugador = crear_tablero()
    tablero_maquina = crear_tablero()

    colocar_barcos(tablero_jugador)
    colocar_barcos(tablero_maquina)

    print("Tableros creados y barcos colocados.")
    turno = 0  # 0 = jugador, 1 = máquina

    while True:
        if turno == 0:
            print("\nTu tablero:")
            mostrar_tablero(tablero_jugador, ocultar_barcos=False)
            print("Tablero enemigo:")
            mostrar_tablero(tablero_maquina, ocultar_barcos=True)

            try:
                fila = int(input("Fila (0-9): "))
                col = int(input("Columna (0-9): "))
                if not (0 <= fila <= 9 and 0 <= col <= 9):
                    print("Coordenadas fuera de rango.")
                    continue
            except ValueError:
                print("Entrada no válida.")
                continue

            disparar((fila, col), tablero_maquina)

            if verificar_victoria(tablero_maquina):
                print("Has hundido todos los barcos enemigos. ¡YOU WIN!")
                break

            turno = 1
        else:
            print("\nTurno de la máquina...")
            casilla = disparo_aleatorio(tablero_jugador)
            disparar(casilla, tablero_jugador)

            if verificar_victoria(tablero_jugador):
                print("La máquina hundió todos tus barcos. YOU LOSE.")
                break

            turno = 0

if __name__ == "__main__":
    juego()
