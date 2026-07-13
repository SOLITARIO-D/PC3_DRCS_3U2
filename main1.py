from E2_DRCS import Rectangulo, Circulo, probar_figura
def main():
    while True:
        menu = """
AREA Y PERIMETRO DE FIGURAS GEOMETRICAS

1 - Rectangurlo
2 - Circulo
3 - Salir
Ingrese una Opcion: """
        opcion = input(menu)
        # Opción 1: Calcular Rectángulo
        if opcion == '1':
            base = float(input('Ingrese Base:'))
            altura = float(input('Ingrese Altura: '))
            r = Rectangulo(base, altura)
            probar_figura(r)
            # Opción 2: Calcular Círculo
        elif opcion == '2':
            radio = float(input('Ingrese Radio:'))
            c = Circulo(radio)
            probar_figura(c)
        # Opción 3: Salir del programa
        elif opcion == '3':
            print('Cerrando sistema')
            break
        # Validación de errores
        else:
            print('Opción incorrecta')

if __name__ == '__main__':
    main()