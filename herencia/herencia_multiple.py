
class Persona:
    def __init__ (self, nombre, edad, nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
    
    def hablar(self):
        print("Hola estoy habalndo un poco")

class Artista:
    def __init__(self, habilidad):
        self.habilidad = habilidad
    
    def mostrar_habilidad(self):
        return f"Mi habilidad es {self.habilidad}"

class Empleado(Persona):
    def __init__(self, nombre, edad, nacionalidad, trabajo, salario):
        super().__init__(nombre,edad,nacionalidad)
        self.trabajo = trabajo
        self.salario = salario

# Herencia Multiple
class EmpleadoArtista(Persona, Artista):
    def __init__(self,nombre, edad, nacionalidad, habilidad, salario, empresa):
        Persona.__init__(self, nombre, edad, nacionalidad)
        Artista.__init__(self, habilidad)
        self.salario = salario
        self.empresa = empresa

    def presentarse(self):
        return f"Hola soy: {self.nombre}, tengo {self.edad}, {super().mostrar_habilidad()} y trabajo en {self.empresa}"

empleado_artista1 = EmpleadoArtista("Luis", 28, "Colombiano", "Pintor", 40000, "Arte S.A.")
print(empleado_artista1.presentarse())

# Comparar si una clase esta heredando de otra
herencia = issubclass(EmpleadoArtista, Persona)
print(herencia)

# Comprobar si un objecto es una instancia de una clase
instancia = isinstance(empleado_artista1 , EmpleadoArtista) 
print(instancia)