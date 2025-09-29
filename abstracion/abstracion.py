
class Auto:
    def __init__(self):
        self.__estado = "apagado"

    def encender(self):
        self.__estado = "encendido"
        print("El auto está encendido")
    
    def conducir(self):
        if self.__estado == "apagado":
            self.encender()
            print("Estas conducionedo el auto")
        else:
            print("El auto está apagado, no puedes conducir")

auto = Auto()
auto.conducir()