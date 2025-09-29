
class Estudiante:

    def __init__(self, nombre, edad, grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado

    def estudiar(self):
        print(f"El estdudiante {self.nombre} esta Estudiando")



nombre = input("Ingrese el nombre del estudiante: ")
edad = input("Ingrese la edad del estudiante: ")
grado = input("Ingrese el grado del estudiante: ")

estudiante1 = Estudiante(nombre, edad, grado)

print(f"""
      Datos del estudiante:
      El estudiante se llama {estudiante1.nombre} \n\n, 
      tiene {estudiante1.edad} \n 
      esta en el grado {estudiante1.grado} \n
""")


while True:
    estudiar = input("Escribe Estudiar\n")
    if (estudiar.lower() == "estudiar"):
        estudiante1.estudiar()
    

    