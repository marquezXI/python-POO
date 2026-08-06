from abc import ABC, abstractmethod
import random
from rich import print


class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []

    def atacar(self, alvo, forca = 50):
        if self.vida > 0  and alvo.vida > 0 :
            golpe = self.golpes[random.randrange(0, len(self.golpes))]
            print(f'[red]{self.nome}[/]({self.vida}) atacou [red]{alvo.nome}[/]({alvo.vida})  com um [blue]{golpe}[/]')
            alvo.receber_dano(forca)
        else:
            print(f'O ataque {self.nome} -> {alvo.nome} não pode acontecer')

    def receber_dano(self, dano):
        fator = random.randint(0,dano)
        self.vida = self.vida -fator
        if self.vida <0:
            self.vida = 0
        print(f'[blue]{self.nome}[/] sofreu  [red]dano de {fator}[/]')



    @abstractmethod
    def curar(self):
        pass




class Guerreiro(Personagem):

    def __init__(self, nome, vida):
         super().__init__(nome, vida)
         self.golpes = ['socos', 'golpe de machado', 'pulo giratorio']

    def curar(self):
        fator =  random.randint(0,100)
        self.vida += fator
        print(f'{self.nome} enrolou uma atadura nos ferimentos e [green]recuperou {fator}[/]')





class Mago(Personagem):

    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ['bola de fogo', 'raio de luz', 'magia estatica']

    def curar(self):
        fator = random.randint(0, 100)
        self.vida += fator
        print(f'{self.nome} enrolou uma atadura nos ferimentos e [green]recuperou {fator}[/]')