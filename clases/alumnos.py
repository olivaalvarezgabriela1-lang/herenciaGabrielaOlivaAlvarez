
from clases.persona import Persona

class Alumno(Persona):
    def __int__(self):
        super().__int__()
        self.cuenta = ""
        
    def leerDatosAlumno(self):
        self.cuenta = input("Cuentas: ")
        
    def mostrarDatosAlumnos(self):
        print(self.cuenta)