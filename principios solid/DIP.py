
#Principio de inversión de dependencias.
#Las clases deben depender de abstracciones, no de implementaciones concretas.
#Ejemplo: un coche depende de un motor abstracto, no de un tipo específico de motor.
# Este ejemplo igual es una forma incorrecta de cumplir con el principio, la subClase no debe ser mas importante que la clase base


class Diccionario:
    def verificar_palabra(self, palabra):
        #Logica para verificar palabras
        pass

class CorrectorOrtografico:
    def __init__(self):
        self.diccionario = Diccionario()
    
    def corregir_texto(self, texto):
        #Usamos el diccionario para corregir el texto
        pass

