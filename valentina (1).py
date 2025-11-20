import random

preguntas = [
    ["Perro", "Gato", "Loro", "Lobo", "¿Qué animal maulla?", "2"]
]

def juego():
    print("Inicio el juego...")

    preguntas_backup = preguntas.copy()
    puntuacion = 0
    errores = 0

    while True:
        if errores == 3:
            print(f"Perdiste, tuviste 3 errores. Puntuación: {puntuacion}")
            break
        if len(preguntas_backup) == 0:
            print(f"Ganaste, respondiste todas las preguntas. Puntuación: {puntuacion}")
            break

        pregunta = random.choice(preguntas_backup)
        preguntas_backup.remove(pregunta)

        print("Pregunta:", pregunta[4])
        for i in range(4):
            print(f"{i + 1} = {pregunta[i]}")


        respuesta = input("Escribe el número de la respuesta correcta: ")

        if respuesta == pregunta[5]:
            puntuacion += 1
            print(f"Correcto, puntos actuales: {puntuacion}")
        else:
            errores += 1
            print(f"Incorrecto, errores: {errores}")

def crear_pregunta():
    nueva_pregunta = []
    for i in range(6):
        if i < 4:
            opcion = input(f"Escribe la opción {i + 1}: ")
            nueva_pregunta.append(opcion)
        elif i == 4:
            texto = input("Escribe la pregunta: ")
            nueva_pregunta.append(texto)
        else:
            correcta = input("Número de la opción correcta [1-4]: ")
            nueva_pregunta.append(correcta)

    preguntas.append(nueva_pregunta)
    print("Pregunta añadida.")

while True:
    print("------------------------------")
    print("1 - Iniciar juego de preguntas")
    print("2 - Crear pregunta")
    print("3 - Salir")
    print("------------------------------")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        juego()
    elif opcion == "2":
        crear_pregunta()
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print("Opción incorrecta")
