"""
Taller 1 - Lenguajes y Alfabetos (version simple)
"""

import random

alfabeto = []
lenguaje = []


def agregar_simbolo(simbolo):
    if simbolo not in alfabeto:
        alfabeto.append(simbolo)
    print("Alfabeto actual:", alfabeto)


def generar_cadena(longitud):
    cadena = ""
    for i in range(longitud):
        cadena += random.choice(alfabeto)
    return cadena


def generar_n_cadenas(n, longitud):
    for i in range(n):
        cadena = generar_cadena(longitud)
        print("Cadena aleatoria:", cadena)
        print("Longitud:", len(cadena))


def agregar_cadena_lenguaje(cadena):
    lenguaje.append(cadena)
    print("Lenguaje actual:", lenguaje)


def pertenece(cadena):
    return cadena in lenguaje


# ---------------- MENU ----------------

while True:
    print("\n1. Agregar simbolo al alfabeto")
    print("2. Generar cadenas aleatorias")
    print("3. Agregar cadena al lenguaje")
    print("4. Verificar si una cadena pertenece al lenguaje")
    print("0. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        entrada = input("Simbolo(s) a agregar: ")
        for simbolo in entrada.split(","):
            agregar_simbolo(simbolo.strip())

    elif opcion == "2":
        n = int(input("Cuantas cadenas quieres generar? "))
        longitud = int(input("Longitud de cada cadena: "))
        generar_n_cadenas(n, longitud)

    elif opcion == "3":
        entrada = input("Cadena(s) a agregar: ")
        for cadena in entrada.split(","):
            agregar_cadena_lenguaje(cadena.strip())

    elif opcion == "4":
        cadena = input("Cadena a verificar: ")
        print(f"¿'{cadena}' pertenece al lenguaje? -> {pertenece(cadena)}")

    elif opcion == "0":
        break

    else:
        print("Opcion no valida")
