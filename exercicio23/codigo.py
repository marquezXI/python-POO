from abc import ABC, abstractmethod


class Poligono(ABC):
    def __init__(self,lados=0):
        self.qtd_lados = lados

    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass


class Quadrado(Poligono):

    def __init__(self,lado = 0):
        super().__init__(4)
        self.lado = lado


    def perimetro(self):
        return 4 * self.lado



    def area(self):
        return self.lado ** 2


class Circulo(Poligono):

    def __init__(self,r=0):
        super().__init__(r)
        self.r = r

    def perimetro(self):
        return self.r * 2 * 3.14

    def area(self):
        return (self.r **2) * 3.14
