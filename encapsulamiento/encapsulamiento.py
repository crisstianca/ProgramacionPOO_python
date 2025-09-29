
class Persona:
    def __init__(self, nombre, edad):
        self.__nombre = nombre  # Atributo privado
        self.__edad = edad      # Atributo privado

    # Método getter para nombre
    def get_nombre(self):
        return self.__nombre
    
    # Método setter para nombre
    def set_nombre(self, new_nombre):
        self.__nombre = new_nombre

persona_1 = Persona("Cristian", 27)
print(persona_1.get_nombre())  

persona_1.set_nombre("Juan")
print(persona_1.get_nombre())