class Funcionario:
    def __init__(self,nome,setor,cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo



    def adm(self):
        return f'Olá, sou {self.nome} e sou {self.cargo} do setor de {self.setor}'




f1 = Funcionario('Jonas','Administração','Diretor')
print(f1.adm())
