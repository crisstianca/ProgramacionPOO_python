
class Persona:
    def __init__ (self, nombre, edad, nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
    
    def hablar(self):
        print("Hola estoy habalndo un poco")

class Empleado(Persona):
    def __init__(self, nombre, edad, nacionalidad, trabajo, salario):
        super().__init__(nombre,edad,nacionalidad)
        self.trabajo = trabajo
        self.salario = salario

persona1 = Persona("Juan", 23, "Mexicano")
persona1.hablar()

empleado1 = Empleado("Ana", 30, "Argentina", "Ingeniera", 50000)
empleado1.hablar()
