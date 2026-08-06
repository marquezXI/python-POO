class Gafanhoto:
    """
ESSA CLASSE CRIA UM GAFANHOTO, QUE  É UMA PESSOA QUE TEM NOME E IDADE

PARA CRIAR UMA NOVA PESSOA, USE
VARIAVEL = GAFANHOTO(NOME,IDADE)
    """
    def __init__(self,n = 'vazio', i =0):
        self.nome =n  #metodo construtor
        self.idade  = i


    def aniversario(self):
        self.idade = self.idade + 1


    def __str__(self): #dunder method
        f'{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade.'

    def __getstate__(self):
        return f'Estado: nome = {self.nome} idade = {self.idade}'

#declaração de objeto
g1 = Gafanhoto('Maria', 17)
g1.aniversario()
# print(g1)
print(g1.__dict__)
print(g1.__getstate__())


g2 = Gafanhoto('Mauro',54)
print(g2)
print(g2.__getstate__)
print(g1.__class__)
# print(g1.__doc__)

