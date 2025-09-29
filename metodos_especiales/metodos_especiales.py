
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"Persona(nombre={self.nombre}, edad={self.edad})"

    def __repr__(self):
        return f"Persona('{self.nombre}', {self.edad})"
    
    def __add__(self, otro):
        nuevo_valor = self.edad + otro.edad
        return Persona(self.nombre + otro.nombre, nuevo_valor)
    

persona_1 = Persona("Juan", 30)
persona_2 = Persona("Cristian", 27)

nueva_persona = persona_1 + persona_2
print(nueva_persona)          