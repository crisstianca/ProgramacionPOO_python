import os
os.system("clear")

class Personaje:
    def __init__(self, nombre, fuerza, velocidad):
        self.nombre = nombre
        self.fuerza = fuerza
        self.velocidad = velocidad

    def __repr__(self):
        return f"Personaje creado: {self.nombre } (Fuerza: { self.fuerza} , Velocidad: {self.velocidad})" 

    def __add__(self , otro_pj):
        nuevo_nombre = self.nombre + "-" + otro_pj.nombre
        nueva_fuerza = round(((self.fuerza + otro_pj.fuerza)/2) ** 1.5)
        nueva_velocidad = round(((self.velocidad + otro_pj.velocidad)/2) ** 1.5)
        return Personaje(nuevo_nombre, nueva_fuerza, nueva_velocidad)


personajes_list = []

while True:
    opcion = input("\nElige una de las opciones:\n1. Crear Personaje\n" \
                    "2. Fusionar personajes:\n" \
                    "3. Mostrar personajes:\n" \
                    "4. Salir\n")

    if opcion == "1":
        nombre = input("\nAgrega el nombre del personaje:\n")
        fuerza = int(input("Agrega la fuerza del personaje:\n"))
        velocidad = int(input("Agrega la velocidad del personaje:\n"))

        personaje_creado = Personaje(nombre, fuerza, velocidad)
        personajes_list.append(personaje_creado)

        print(personaje_creado)
    
    elif opcion == "2":
        if (len(personajes_list) < 2):
            print("No hay suficientes personajes para fusionar, Crema mas con la opcion 1")
        else:
            for i, personaje in enumerate(personajes_list):
                print(f"{i} - personaje: {personaje.nombre} (Fuerza: {personaje.fuerza}, Velocidad: {personaje.velocidad})")

            print("Esoge un indice del personaje a fusionar")
            while True:
                indice1 = int(input("Elige el primer personaje (indice):\n"))
                if indice1 >= len(personajes_list):
                    print("Indice no valido, intenta de nuevo")
                else:
                    break

            while True:
                indice2 = int(input("Elige el segundo personaje (indice):\n"))
                if indice2 >= len(personajes_list):
                    print("Indice no valido, intenta de nuevo")
                elif indice1 == indice2:
                    print("No puedes fusionar el mismo personaje, intenta de nuevo")
                else:
                    personaje_fusionado = personajes_list[indice1] + personajes_list[indice2]
                    personajes_list.append(personaje_fusionado)
                    print(f"Personaje fusionado: {personaje_fusionado}")
                    break
    
    elif opcion == "3":
        if  len(personajes_list) == 0:
            print("No hay personajes creados.")
        else:
            for i, personaje in enumerate(personajes_list):
                print(f"{i} - personaje: {personaje.nombre} (Fuerza: {personaje.fuerza}, Velocidad: {personaje.velocidad})")

    elif opcion == "4":
        print("Saliendo...")
        break
    else:
        print("Opción no válida, intenta de nuevo.")

