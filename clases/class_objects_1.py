
# Estructura Basica de una Clase

class Celular:
    # Atributos
    tipo = "Smatrphone"

    # Metodo
    def __init__ (self, modelo, marca, camara):
        self.modelo = modelo
        self.marca = marca
        self.camara = camara

    def show(self):
        print(f"El celular es un {self.marca} modelo {self.modelo} y tiene una camara de {self.camara} MP y el Tipo de celular es {self.tipo}")
    
# Crear un objeto
celular1 = Celular("Iphone 17", "Apple", 40)
celular1.show()