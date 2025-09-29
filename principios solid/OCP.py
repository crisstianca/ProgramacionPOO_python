# Principio abierto/cerrado.
## ESTE EJEMPLO NO ESTA MUY BIEN REALIZADO EN LAS FUNCIONES, POR LO QUE NO TIENE UN BUEN SENTIDO
## SE REALIZO PARA SOLO ENTENDER EL PRINCIPIO QUE ES HACER HERENCIA DE UNA FORMA QUE NO SE MODIFIQUE LA CLASE PADRE

class Notificador():
    def __init__(self, usuario, mensaje):
        self.usuario = usuario
        self.mensaje = mensaje
    
    def notificar(self):
        raise NotImplementedError
    
class NotificadorEmail(Notificador):
    def Notificar(self):
        print(f"Enviando mensaje por Email { self.usuario.email}")

class NotificadorSMS(Notificador):
     def Notificar(self):
        print(f"Enviando mensaje por SMS { self.usuario.sms}")