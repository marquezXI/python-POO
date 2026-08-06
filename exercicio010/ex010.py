class Avaliacao:
    def __init__(self, nome, diciplina,nota = 0):
        self.nome = nome
        self.diciplina = diciplina
        self._nota = nota

    # criando um atributo validavel
    @property
    def nota(self): #getter
        def nota(self):
            return self._nota


    @nota.setter
    def nota(self,valor):
        if 0<=valor<=10:
            self._nota = valor
        else:
            print("Nota invaida")


    @nota.deleter
    def nota(self):
        pass