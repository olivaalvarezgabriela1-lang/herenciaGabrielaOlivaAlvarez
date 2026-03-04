class Persona(object):
    def __int__ (self):
        self.nombre=""
        self.apellidos=""
        
    def leerDatosPersona (self) :
        self.nombre =input("Nombre")
        self.apellidos=input("Apellidos")
        
    def mostrarDatosPersonas(self):
        print(self.nombre,self.apellidos)   