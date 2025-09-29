
# Principio de segregación de interfaces.
### 
    #Este ejemplo muestra la forma que no debe realizarce, ya que no estamos cumpliendo con el Principio, que nos dice que Los metodos o interfaces
    #No deben utilizarce si no son necesarias, asi como esta el ejemplo de la "clase robot"
    # Tendria que crearse clases mas pequenas y las otras heredar todas las que sean cumplidas
###
from abc import ABC, abstractmethod

class Trabajador(ABC):
    
    @abstractmethod
    def comer(self):
        pass

    @abstractmethod
    def trabajar(self):
        pass

    @abstractmethod
    def dormir(self):
        pass

class Humano(Trabajador):

    def comer(self):
        print("El humano esta comiendo")
        
    def trabajar(self):
        print("El humano esta comiendo")

    def dormir(self):
        print("El humano esta comiendo")

class Robot(Trabajador):

    def comer(self):
        pass
        
    def trabajar(self):
        print("El Robot esta trabajando")

    def dormir(self):
        pass
