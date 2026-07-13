# DRCS
# POO en Python

# Colocamos el color y el texto para poder poner su nombre
import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Denilsson")
print(Fore.RED + titulo + Style.RESET_ALL)

# POO en Python / Ejercicio Clase Universidad
class Universidad:
    def __init__(self, Nombre):
        self.Nombre = Nombre


# Clase Carrera (especialidad del estudiante)
class Carrera:
    def carrera(self, especialidad):
        self.especialidad = especialidad


# Clase Estudiante que hereda de Universidad y Carrera
class Estudiante(Universidad, Carrera):
    def datos(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        # Imprimir los datos completos del estudiante
        print(f"El nombre del estudiante es {self.nombre}, tiene {self.edad} años, "
              f"su especialidad es {self.especialidad}. Estudia en la Universidad {self.Nombre}.")


# Crear objeto Estudiante
persona = Estudiante("Denilsson")
# Asignar la especialidad
persona.carrera("Perito con Especialidad en Computación ")
# Asignar nombre y edad, e imprimir
persona.datos("Castro", 17)