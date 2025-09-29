
from abc import ABC, abstractmethod

class Persona(ABC):

    @classmethod
    @abstractmethod
    def __init__(self, nombre, edad, sexo, actividad):
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.actividad = actividad

    @classmethod
    @abstractmethod
    def hacer_actividad(self):
        pass

    def presentarse(self):
        print(f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años, soy {self.sexo} y trabajo como {self.actividad}.")


class Estudiante(Persona):
    def __init__(self, nombre, edad, sexo, actividad):
        super().__init__(nombre, edad, sexo, actividad)
    
    def hacer_actividad(self):
        print(f"La actvidad que realiza es: {self.actividad}")

class Trabajador(Persona):
    def __init__(self, nombre, edad, sexo, actividad):
        super().__init__(nombre, edad, sexo, actividad)
    
    def hacer_actividad(self):
        print(f"Actualmente soy trabajador en el rubro de: {self.actividad}")


estduiante_1 = Estudiante("Juan", 30, "masculino", "ingeniero")  
estduiante_1.presentarse()
estduiante_1.hacer_actividad()

trabajador_1 = Trabajador("Cristian", 27, "masculino", "Programador")
trabajador_1.presentarse()  
trabajador_1.hacer_actividad()