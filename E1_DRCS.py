# DRCS
# POO en Python

import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Denilsson")
print(Fore.RED + titulo + Style.RESET_ALL)

# -------------------------------------------------
#  Clase base Animal
# -------------------------------------------------

class Animal:
    def __init__(self, nombre):
        self.nombre = nombre # Nombre del animal

    def sonido(self):
        pass # Método que sera sobreescrito por las clases hijas

    def descripcion(self):
        return f"🐕Soy un animal llamado {self.nombre}"

# -------------------------------------------------
#  Clase hija perro
# -------------------------------------------------

class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre) # Llamamos al constructor de animales
        self.raza = raza # Atributo propio del perro

    def sonido(self):
        return "🐶Guau Guau " # Sonido del perro

    def descripcion(self):
        return f"🐩Soy un perro llamado {self.nombre}, de raza {self.raza}"

# --------------------------------------------------
# Clase hija Gato
# --------------------------------------------------

class Gato(Animal):
    def __init__(self, nombre, color):
        super().__init__(nombre)  # Llamamos al constructor de Animal
        self.color = color  # Atributo propio del gato

    def sonido(self):
        return "🐈Miau Miau"  # Sonido del gato

    def descripcion(self):
        return f"🐈‍⬛Soy un gato llamado {self.nombre}, de color {self.color}"

# --------------------------------------------------
# Función para probar animales
# --------------------------------------------------

def probar_animal(animal):
    print(animal.descripcion())
    print("🔈Sonido:", animal.sonido())