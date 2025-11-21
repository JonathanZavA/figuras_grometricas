class figura_geometrica:
    def __init__(self, ancho, alto):
        self._ancho = ancho
        self._alto = alto

    @property
    def ancho(self):
        return self._ancho

    @ancho.setter
    def ancho(self, ancho):
        if ancho <= 0:
            raise ValueError('El ancho no puede ser menor o igual que cero.')
        self._ancho = ancho

    @property
    def alto(self):
        return self._alto

    @alto.setter
    def alto(self, alto):
        if alto <= 0:
            raise ValueError('El ancho no puede ser menor o igual que cero.')
        self._alto = alto

    def area(self):
        return self._ancho * self._alto

    def perimetro(self):
        pass

    def __str__(self):
        return f"Detalles de la figura\nAncho: {self._ancho}\nAlto: {self._alto}"



