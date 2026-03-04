from clases.persona import Persona

class Profesor(Persona):
    def __int__(self):
        super().__int__()
        self.clave = ""
        
    def leerDatosProfesores(self):
        self.clave = input("Clave: ")
        
    def mostrarDatosProfesores(self):
        print(self.clave)