
def mayusculas(func):
    def envoltura():
        resultado = func()
        return resultado.upper()
    return envoltura

def signos(func):
    def envoltura():
        resultado = func()
        return f"¡¡ {resultado} !!"
    return envoltura

@mayusculas
@signos
def saludar():
    return "hola mundo"

print(saludar())
