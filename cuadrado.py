from figura_geometrica import Figura_geometrica

class Cuadrado(Figura_geometrica):
    def __init__(self, lado):
        super().__init__(lado, lado)

    def area(self):
        return self._ancho * self._alto

    def perimetro(self):
        return 4 * self._ancho

    def __str__(self):
        return f'Detalles del cuadrado\nLado: {self._ancho}'

