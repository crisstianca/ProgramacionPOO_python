
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    def persona_info(self):
        print(f"La persona se llama {self.nombre} y tiene {self.edad} años.")

class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre, edad)
        self.grado = grado

    def estudiante_grado(self):
        print(f"está en el grado {self.grado}.")
    
estudiante_1 = Estudiante("Crsitian", 27, "6to")
print(estudiante_1.nombre)
print(estudiante_1.edad)
print(estudiante_1.grado)
estudiante_1.estudiante_grado()