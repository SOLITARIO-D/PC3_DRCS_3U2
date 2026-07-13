# Importamos las clases perro, gato y la función probar_animal
from E1_DRCS import Perro, Gato, probar_animal

def main():
    while True:
        menu = """
        🪺PROGRAMA DE ANIMALES
        1 - 🐶Crear Perro
        2 - 😺Crear Gato
        3 - 💨Salir
        >>. Ingrese una opción: """
        opcion = input(menu)

        if opcion == '1':
            nombre = input(">. Ingrese el nombre del perro: ")
            raza = input(">.Ingrese la raza del perro: ")

            # CAMBIO AQUÍ: Usamos 'mi_perro' en lugar de 'perro'
            mi_perro = Perro(nombre, raza)
            probar_animal(mi_perro)

        elif opcion == '2':
            nombre = input("Ingrese el nombre del gato: ")
            color = input("Ingrese el color del gato: ")

            # CAMBIO AQUÍ: Usamos 'mi_gato' en lugar de 'gato'
            mi_gato = Gato(nombre, color)
            probar_animal(mi_gato)

        elif opcion == '3':
            print("🔒Cerrando sistema...")
            break

        else:
            print("❎Opción incorrecta, intente de nuevo.")


if __name__ == '__main__':
    main()