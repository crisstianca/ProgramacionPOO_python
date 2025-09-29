
def decorador(func):
    def funcion_modificada():
        print("Antes de la función")
        func()
        print("Después de la función")
    return funcion_modificada

# def saludo():
#     print("¡Hola, mundo!")

# saludo_modificado = decorador(saludo)
# saludo_modificado()

@decorador
def saludo():
    print("Hola Mundo")

saludo()