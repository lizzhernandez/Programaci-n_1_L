# ============================================================
#  EL CORAZÓN QUE BAILA  (De  Scratch a Python)
# ============================================================
import time  # para hacer pausas, como "esperar 1 segundos" en Scratch

# ---------- Variables iniciales ----------
puntos = 0                      # acumulador (como la lista "aumentar puntos")
bailes_hechos = 0               # contador de cuántas veces bailó
fondos = ["Basketball 1", "Basketball 2", "Escuela"]
fondo_actual = 0                # posición del fondo en la lista

# Pasos de baile (cada uno es un "disfraz" del corazón)
pasos = ["(\\o/) <3", "(/o\\) <3", "(-o-) <3", "(>o<) <3"]
# Notas de la canción "Baila mi corazón"
notas = ["♪", "♫", "♪♪", "♫♫"]

# ---------- Saludo inicial (Scratch: decir / pensar) ----------
print("Fondo:", fondos[fondo_actual])
print("Corazón dice: ¡Hola! amiguis")
time.sleep(1)
print("Corazón piensa: bailaremos hoy...")
time.sleep(1)

jugando = True

# ---------- Ciclo principal ----------
while jugando:

    # --- Preguntar y validar la respuesta (while + break/continue) ---
    while True:
        respuesta = input("Corazón pregunta: ¿Quieres bailar? (si/no): ")
        respuesta = respuesta.strip().lower()   # quita espacios y pasa a minúsculas

        if respuesta == "":                      # no escribió nada
            print("Escribe algo, por favor.")
            continue                             # vuelve a preguntar

        # Operador lógico compuesto: acepta varias formas de decir "sí" o "no"
        if respuesta == "si" or respuesta == "sí" or respuesta == "s":
            respuesta = "si"
            break                                # respuesta válida, salimos
        elif respuesta == "no" or respuesta == "n":
            respuesta = "no"
            break
        else:
            print("No entendí, responde si o no.")

    # --- Decisión principal (Scratch: si respuesta = SI entonces / si no) ---
    if respuesta == "si":
        print("\nCorazón: ¡Vamos a bailar!")

        # Elegir velocidad (comparaciones múltiples con if/elif/else)
        print("1 = lento, 2 = normal, 3 = rápido")
        velocidad = input("Elige la velocidad: ").strip()

        if velocidad == "1":
            pausa = 0.8
        elif velocidad == "2":
            pausa = 0.5
        elif velocidad == "3":
            pausa = 0.2
        else:
            print("Opción no válida, usaré velocidad normal.")
            pausa = 0.5

        # Cambiar de fondo (Scratch: siguiente fondo)
        fondo_actual = fondo_actual + 1
        if fondo_actual >= len(fondos):          # si ya pasó el último, vuelve al primero
            fondo_actual = 0
        print("Fondo:", fondos[fondo_actual])

        print("\n♪ Suena: Baila mi corazón ♪\n")

        # Bucles anidados: for de rondas y dentro for de pasos
        for ronda in range(1, 4):                # 3 rondas
            print("--- Ronda", ronda, "---")
            for i in range(len(pasos)):          # 4 pasos por ronda
                print(pasos[i], "  ", notas[i])
                puntos = puntos + 10             # acumulador de puntos
                time.sleep(pausa)

        bailes_hechos = bailes_hechos + 1        # contador
        print("\nCorazón: ¡Qué bailecito!")
        print("Puntos acumulados:", puntos)
        print("Bailes realizados:", bailes_hechos)

        # ¿Otra vez? Solo continúa si dice si
        otra = input("\n¿Quieres bailar otra vez? (si/no): ").strip().lower()
        if otra == "si" or otra == "sí" or otra == "s":
            print("¡Perfecto!\n")
            continue                             # regresa al inicio del while
        else:
            print("Corazón: ¡Hasta pronto, vuelve cuando quieras!")
            jugando = False

    else:
        # Respuesta "no": no baila, se despide
        print("\nCorazón: Hasta pronto, vuelve cuando quieras bailar 💜")
        jugando = False

print("\nFin del programa. Puntos finales:", puntos)