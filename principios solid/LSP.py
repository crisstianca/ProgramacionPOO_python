#Principio de sustitución de Liskov.
## Ejemplo que nos ayuda a decir que todas las subclases deben depender de una clase padre,
## Este ejemplo tampoco esta completo o realiza algo en concreto, solo se uso para entender el principio

class Ave:
    pass

class AveVoladora(Ave):
    def volar(self):
        return "Estoy volando"
    
class AveNoVoladora(Ave):
    pass