from figura_geometrica import Figura_geometrica


class Rectangulo(Figura_geometrica):
    def __init__(self, ancho, alto):
        super().__init__(ancho, alto)

    def area(self):
        return self._ancho * self._alto

    def perimetro(self):
        return 2 * (self._ancho + self._alto)

    def __str__(self):
        return f"Detalles del rectangulo\nAncho: {self._ancho}, Alto: {self._alto}"