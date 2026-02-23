# ============================================
# Juego Interactivo: Humano vs IA
# Minimax - Juego de los Palos
# ============================================

import random

# -------- FUNCIÓN MINIMAX --------
def minimax(palos, turno_max):
    if palos == 0:
        return -1 if turno_max else 1

    if turno_max:
        mejor_valor = -float("inf")
        for movimiento in range(1, 4):
            if palos - movimiento >= 0:
                valor = minimax(palos - movimiento, False)
                mejor_valor = max(mejor_valor, valor)
        return mejor_valor
    else:
        peor_valor = float("inf")
        for movimiento in range(1, 4):
            if palos - movimiento >= 0:
                valor = minimax(palos - movimiento, True)
                peor_valor = min(peor_valor, valor)
        return peor_valor


# -------- MEJOR MOVIMIENTO IA --------
def mejor_movimiento(palos):
    mejor_valor = -float("inf")
    mejor_jugada = None

    for movimiento in range(1, 4):
        if palos - movimiento >= 0:
            valor = minimax(palos - movimiento, False)
            if valor > mejor_valor:
                mejor_valor = valor
                mejor_jugada = movimiento

    return mejor_jugada


# -------- JUEGO INTERACTIVO --------
def jugar():
    print("🎮 Bienvenido al Juego de los Palos")
    print("Reglas:")
    print("- Puedes retirar 1, 2 o 3 palos por turno.")
    print("- Pierde quien retire el último palo.\n")

    palos = 15  # Puedes cambiar el número inicial
    turno_humano = True  # Humano empieza

    while palos > 0:
        print(f"\nPalos restantes: {palos}")
        print("|" * palos)

        if turno_humano:
            while True:
                try:
                    movimiento = int(input("Tu turno. ¿Cuántos palos retiras (1-3)? "))
                    if movimiento in [1, 2, 3] and movimiento <= palos:
                        break
                    else:
                        print("Movimiento inválido. Intenta nuevamente.")
                except ValueError:
                    print("Debes ingresar un número válido.")

            palos -= movimiento

            if palos == 0:
                print("\n💀 Retiraste el último palo. ¡Perdiste!")
                break

            turno_humano = False

        else:
            movimiento = mejor_movimiento(palos)
            print(f"🤖 La IA retira {movimiento} palo(s).")
            palos -= movimiento

            if palos == 0:
                print("\n🎉 ¡La IA retiró el último palo y pierde! ¡Ganaste!")
                break

            turno_humano = True


# -------- INICIAR JUEGO --------
jugar()