"""
EL CORAZON QUE BAILA
Juego de consola en Python (Proyecto final, Programacion I - V2213)

Integrante: [Nombre completo]
Fecha: 2 de diciembre de 2026

Basado en un proyecto de Scratch: un corazon pregunta si quieres bailar.
Si dices que no, se despide. Si dices que si, tienes que guiarlo por la
pista de baile para recoger todas las notas musicales sin quedarte sin
vidas ni sin turnos. La cancion del juego es "Baila mi corazon".
"""

import random   # para colocar notas y charcos en lugares al azar
import time     # para hacer pausas en la animacion del baile


def mostrar_reglas():
    """Muestra el saludo del corazon y las reglas del juego."""
    print("=" * 50)
    print("        EL CORAZON QUE BAILA  <3")
    print("=" * 50)
    print("Corazón dice: ¡Hola! amiguis")
    time.sleep(0.5)
    print("Corazón piensa: bailaremos hoy...")
    time.sleep(0.5)
    print()
    print("REGLAS:")
    print(" - Guía al corazón (♥) por la pista con w, a, s, d.")
    print(" - Recoge todas las notas (♪) para ganar.")
    print(" - Cada nota vale 10 puntos.")
    print(" - Si pisas un charco (X) pierdes una vida.")
    print(" - Pierdes si te quedas sin vidas o sin turnos.")
    print(" - Escribe q si quieres rendirte.")
    print()


def pedir_si_no(mensaje):
    """Pregunta hasta recibir si o no. Regresa True para si y False para no."""
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta == "":
            print("No escribiste nada. Responde si o no.")
            continue
        if respuesta == "si" or respuesta == "sí" or respuesta == "s":
            return True
        elif respuesta == "no" or respuesta == "n":
            return False
        else:
            print("No entendí. Responde si o no.")


def pedir_opcion_numerica(mensaje, minimo, maximo):
    """Pide un numero entero entre minimo y maximo y lo regresa ya validado."""
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("No escribiste nada. Escribe un número.")
            continue
        if not texto.isdigit():
            print("Solo se permiten números, sin letras ni símbolos.")
            continue
        numero = int(texto)
        if numero < minimo or numero > maximo:
            print("El número debe estar entre", minimo, "y", maximo)
        else:
            return numero


def configurar_dificultad(nivel):
    """Regresa (tamano, notas, charcos, vidas, turnos) segun el nivel 1, 2 o 3."""
    if nivel == 1:
        return 5, 4, 3, 3, 30
    elif nivel == 2:
        return 6, 6, 6, 3, 30
    else:
        return 7, 8, 10, 2, 35


def crear_pista(tamano, num_notas, num_charcos):
    """Crea la matriz de la pista y coloca notas (♪) y charcos (X) al azar.

    La casilla (0, 0) queda libre porque ahi empieza el corazon.
    """
    pista = []
    for i in range(tamano):
        fila = []
        for j in range(tamano):
            fila.append(".")
        pista.append(fila)

    libres = []
    for i in range(tamano):
        for j in range(tamano):
            if not (i == 0 and j == 0):
                libres.append((i, j))

    elegidas = random.sample(libres, num_notas + num_charcos)
    for k in range(len(elegidas)):
        f, c = elegidas[k]
        if k < num_notas:
            pista[f][c] = "♪"
        else:
            pista[f][c] = "X"
    return pista


def mostrar_pista(pista, fila_corazon, col_corazon, vidas, puntos, turnos):
    """Imprime el marcador y la pista recorriendola con ciclos anidados."""
    print()
    print("Vidas:", vidas, " Puntos:", puntos, " Turnos:", turnos)
    for i in range(len(pista)):
        linea = ""
        for j in range(len(pista[i])):
            if i == fila_corazon and j == col_corazon:
                linea = linea + "♥ "
            else:
                linea = linea + pista[i][j] + " "
        print(linea)


def contar_notas(pista):
    """Cuenta cuantas notas (♪) quedan en la pista y regresa el total."""
    total = 0
    for fila in pista:
        for casilla in fila:
            if casilla == "♪":
                total = total + 1
    return total


def mover_corazon(pista, fila, col, tecla):
    """Mueve al corazon segun la tecla (w, a, s, d).

    Regresa (nueva_fila, nueva_col, resultado). El resultado puede ser
    "pared", "nota", "charco" o "libre". Si recoge una nota o pisa un
    charco, esa casilla se limpia en la matriz.
    """
    nueva_fila = fila
    nueva_col = col
    if tecla == "w":
        nueva_fila = fila - 1
    elif tecla == "s":
        nueva_fila = fila + 1
    elif tecla == "a":
        nueva_col = col - 1
    elif tecla == "d":
        nueva_col = col + 1

    dentro = (nueva_fila >= 0 and nueva_fila < len(pista)
              and nueva_col >= 0 and nueva_col < len(pista))
    if not dentro:
        return fila, col, "pared"

    casilla = pista[nueva_fila][nueva_col]
    if casilla == "♪":
        pista[nueva_fila][nueva_col] = "."
        return nueva_fila, nueva_col, "nota"
    elif casilla == "X":
        pista[nueva_fila][nueva_col] = "."
        return nueva_fila, nueva_col, "charco"
    else:
        return nueva_fila, nueva_col, "libre"


def calcular_puntaje_final(puntos, turnos_restantes, vidas):
    """Suma bonos por turnos y vidas que sobraron y regresa el puntaje final."""
    return puntos + turnos_restantes * 2 + vidas * 5


def bailar(pasos, cancion, pausa):
    """Animacion de victoria: el corazon baila todos sus pasos."""
    print()
    print("♪ Suena:", cancion, "♪")
    for paso in pasos:
        print("      ", paso)
        time.sleep(pausa)


def jugar_partida(nivel, cancion, pasos):
    """Juega una partida completa. Regresa (gano, puntaje_final)."""
    tamano, num_notas, num_charcos, vidas, turnos = configurar_dificultad(nivel)
    pista = crear_pista(tamano, num_notas, num_charcos)
    fila = 0
    col = 0
    puntos = 0
    recogidas = 0
    gano = False

    while vidas > 0 and turnos > 0:
        mostrar_pista(pista, fila, col, vidas, puntos, turnos)
        tecla = input("Mover (w/a/s/d, q para rendirte): ").strip().lower()

        if tecla == "":
            print("No escribiste nada.")
            continue
        if tecla == "q":
            print("Te rendiste. ¡Vuelve a intentarlo!")
            break
        if tecla != "w" and tecla != "a" and tecla != "s" and tecla != "d":
            print("Tecla no válida. Usa w, a, s, d o q.")
            continue

        fila, col, resultado = mover_corazon(pista, fila, col, tecla)

        if resultado == "pared":
            print("¡Pared! Ahí no puedes bailar. Intenta otra dirección.")
            continue
        elif resultado == "nota":
            puntos = puntos + 10
            paso = pasos[recogidas % len(pasos)]
            recogidas = recogidas + 1
            print("¡Nota!  +10 puntos  ", paso, " ♪", cancion)
        elif resultado == "charco":
            vidas = vidas - 1
            print("¡Splash! Pisaste un charco. Te quedan", vidas, "vidas.")
        else:
            print("El corazón se mueve al ritmo...")

        turnos = turnos - 1
        if contar_notas(pista) == 0:
            gano = True
            break

    puntaje = puntos
    if gano:
        puntaje = calcular_puntaje_final(puntos, turnos, vidas)
    return gano, puntaje


def main():
    """Organiza el programa: reglas, dificultad, partidas y volver a jugar."""
    pasos = ["(\\o/) ♥", "(/o\\) ♥", "(-o-) ♥", "(>o<) ♥"]
    cancion = "Baila mi corazón"

    mostrar_reglas()
    quiere_bailar = pedir_si_no("Corazón pregunta: ¿Quieres bailar? (si/no): ")
    if not quiere_bailar:
        print("Corazón dice: Hasta pronto, vuelve cuando quieras bailar ♥")
        return

    partidas = 0
    victorias = 0
    mejor_puntaje = 0
    jugar = True

    while jugar:
        print()
        print("Canción de hoy:", cancion)
        print("Dificultad: 1 = fácil, 2 = normal, 3 = difícil")
        nivel = pedir_opcion_numerica("Dificultad (1-3): ", 1, 3)

        gano, puntaje = jugar_partida(nivel, cancion, pasos)
        partidas = partidas + 1

        if gano:
            victorias = victorias + 1
            print()
            print("¡GANASTE! Recogiste todas las notas.")
            bailar(pasos, cancion, 0.3)
        else:
            print()
            print("PERDISTE. El corazón se quedó sin ritmo...")

        if puntaje > mejor_puntaje:
            mejor_puntaje = puntaje
        print("Puntaje de esta partida:", puntaje)
        print("Partidas:", partidas, " Victorias:", victorias,
              " Mejor puntaje:", mejor_puntaje)

        jugar = pedir_si_no("\n¿Quieres bailar otra vez? (si/no): ")

    print("Corazón dice: ¡Hasta pronto, vuelve cuando quieras! ♥")


if __name__ == "__main__":
    main()