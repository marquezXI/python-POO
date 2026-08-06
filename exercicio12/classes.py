from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome=''):
        self.nome = nome

    @abstractmethod
    def emitir_som(self):
        print(f'{self.nome} é {self.__class__.__name__} e esta emitindo um som.')

class Pato(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer "QUANK QUANK "')


class Cachorro(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer "AU AU AU"')

class Spitz(Cachorro):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer "au aua ua au a ua uaua uauauau"')


class Pitbul(Cachorro):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer "RUF RUF"')



class Gato(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer "MIAU MIAU "')



class Galinha(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de dizer "PO PO PO "')