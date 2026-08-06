from rich import print
from rich.panel import Panel

class Churrasco:
    consumo_padrao = 0.400
    preco_kg = 82.40


    def __init__(self, titulo, quant):
        self.titulo = titulo
        self.participantes = quant

    def __str__(self):
        return f'Esse é {self.titulo} com {self.participantes} pessoas participando.'

    def calcular_qtd_carne_(self):
        return self.participantes * Churrasco.consumo_padrao

    def calcular_custo_total(self):
        return self.calcular_qtd_carne_() * self.__class__.preco_kg

    def calcular_custo_individual(self):
        return self.calcular_custo_total() / self.participantes

    def analisar(self):
        conteudo =f'Analisando [green]{self.titulo}[/] com [blue]{self.participantes} convidados [/]'
        conteudo += f'\nCada participante comerá {Churrasco.consumo_padrao}Kg e cada Kg custa R${Churrasco.preco_kg:.2f}'
        conteudo += f'\nRecomendo [blue]comprar {self.calcular_qtd_carne_():.3f}Kg[/] de carne.'
        conteudo += f'\nO custo total será de [green]R${self.calcular_custo_total():,.2f}[/]'
        conteudo += f'\nCada pessoa pagará [yellow]R${self.calcular_custo_individual():,.2f}[/] para participar.'
        painel = Panel(conteudo, title=self.titulo)
        print(painel)


c1 = Churrasco('Churras dos amigos',15)
c1.analisar()

c2 = Churrasco('Festa do fim de ano',80)
c2.analisar()