from cuadrado import Cuadrado
from rectangulo import Rectangulo

def sumar_areas(figuras):
    total = 0
    for figura in figuras:
        total += figura.area()
    return total


def sumar_perimetros(figuras):
    total = 0
    for figura in figuras:
        total += figura.perimetro()
    return total

if __name__ == "__main__":
    # Objetos con valores correctos asignados en cuadrados
    c1 = Cuadrado(4)
    c2 = Cuadrado(7)
    # Con valores inválidos
    print('Error en la creación de los objetos por asignar valores incorrectos')
    try:
        c1_invalido = Cuadrado(-4)
    except ValueError as e:
        print(f'Error: {e}')



    # Objetos con valores correctos asignados en rectangulos:
    r1 = Rectangulo(5,10)
    r2 = Rectangulo(2,10)
    # Con valores inválidos
    try:
        r1_invalido = Rectangulo(-5,10)
    except ValueError as e:
        print(f'Error: {e}')


    # Mostrar área, perímetro, valores,
    print('\nMostrar valores')
    print(f'Área: {r1.area()},perimetro: {r1.perimetro()},alto: {r1.alto},ancho: {r1.ancho}')
    print(f'Área: {c2.area()},perimetro: {c2.perimetro()},alto: {c2.alto},ancho: {c2.ancho}')

    # Modificar valores
    # validos
    r1.ancho = 7
    c2.largo = 9
    # incorrectos
    print('\nModificar con un valor incorrecto')
    try:
        r1.ancho = -70
    except ValueError as e:
        print(f'Error: {e}')


    # Impresión del objeto
    print('\nImpresion del objeto')
    print(r1)


    # lista de los objetos
    figuras = [c1,c2,r1,r2]

    sum_areas = sumar_areas(figuras)
    sum_perimetros = sumar_perimetros(figuras)
    print(f'\nSuma de los perimetros: {sum_perimetros}\nSuma de las areas: {sum_areas}')


