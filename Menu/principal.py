from clases.alumnos import Alumno
from clases.profesores import Profesor

def menu_principal():
    
    while True:
        print("****Menú****")
        print("1. Herencia simple")
        print("2. Herencia multiple")
        print("3.Salir")
        op = int(input("Ingrese la opción deseada: "))
        match(op):
            case 1:
                alumno = Alumno()
                alumno.leerDatosPersona()
                alumno.leerDatosAlumno()
                alumno.leerDatosPersona()
                alumno.mostrarDatosAlumnos()
                
                prof = Profesor()
                prof.leerDatosProfesores()
                prof.mostrarDatosProfesores()
            case 2:
                pass
            case 3:
                print("hasta luego")
                break
            case _:
                print("Dato inválido")
                