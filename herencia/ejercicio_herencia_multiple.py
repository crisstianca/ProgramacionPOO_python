
class Animal:
    def comer(self):
        print("El animal está comiendo.")

class Mamifero(Animal):
    def amamantar(self):
        print("El mamífero está amamantando a sus crías.")

class Ave(Animal):
    def volar(self):
        print("El ave está volando.")

class Murcielago(Mamifero, Ave):
    def volarMur(self):
        print("El murciélago está volando.")

murcielago1 = Murcielago()
murcielago1.comer()
murcielago1.amamantar()
murcielago1.volar()