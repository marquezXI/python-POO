from abc import ABC, abstractmethod


class veiculo(ABC):
    def __init__(self, distancia):
        self.distancia = distancia
        self.frete = 0

    @abstractmethod
    def calc_frete(self):
        pass

class Moto(veiculo):
    fator = 0.50
    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        self.frete = self.distancia * Moto.fator
        return f"R$ {self.frete:.2f}"


class Caminhao(veiculo):
    fator = 1.20
    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        if self.distancia < 50:
            self.frete = 0
            return f'Não podemos rodar abaixo de 50 Km'
        else:
            self.frete = self.distancia * Caminhao.fator
            return f'R$ {self.frete:.2f}'


class Drone(veiculo):
    fator = 9.50
    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        if self.distancia > 10:
            self.frete = 0
            return 'não podemos ultrapassar o raio de 10 Km'
        else:
            self.frete = self.distancia * Drone.fator
            return f'R$ {self.frete:.2f}'