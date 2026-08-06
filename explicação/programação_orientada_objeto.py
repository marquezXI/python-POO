# vendedor = 'lira'
#
# venda = 1000
#
# meta = 500
#
# if venda >= meta:
#     print('bateu a meta')
# else:
#     print('não bateu a meta')


class Vendedor():
    def __init__(self,nome):#cria um vendedor#dentro do parentese é colocado os atributos do vendedor
        self.nome = nome
        self.vendas = 0

    def vendeu(self, vendas):
        self.vendas = vendas

    def bateu_meta(self, meta):
        if self.vendas > meta:
            print(self.nome,'Bateu a meta')
        else:
            print(self.nome,'Não bateu a meta')


vendedor1= Vendedor('lira')
vendedor1.vendeu(1000)
vendedor1.bateu_meta(600)

vendedor2 = Vendedor('alon')
vendedor2.vendeu(300)
vendedor2.bateu_meta(600)