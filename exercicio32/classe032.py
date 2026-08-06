from hashlib import sha256

class ContaBancaria:
    """
criar uma conta bancaria e perimite fazer saques e depositos
    """
    def __init__(self, id:int, nome, saldo:float =0, chave = None):
        self.__id = id
        self._titular = nome
        self.__saldo = saldo
        if chave is None:
            chave = self.pede_senha()
        self.__hash = sha256(chave.encode()).hexdigest()
        print(f'Conta {self.__id} criada com sucesso. Saldo atual de R${self.__saldo:,.2f} de saldo')

    def pede_senha(self) -> str:

        from pwinput import pwinput
        while True:
            senha = str(pwinput('senha:')).strip()
            if len(senha)  >= 6:
                break

        return senha


    def validar_senha(self,chave):
        usuario = sha256(chave.encode()).hexdigest()
        if usuario == self.__hash:
            return True
        else:
            return False


    def __str__(self):
        # return f'A conta {self.id} de {self.titular} tem R${self.saldo:,.2f} de saldo.'
        return f"Estado atual da conta: {self.__dict__}"

    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f'Deposito de R${valor:,.2f} autorizado na conta {self.__id} ')

    def sacar(self, valor:float, chave = None):
        valor = abs(valor)

        if chave is None:
            chave = self.pede_senha()

        if self.validar_senha(chave):
            if valor > self.__saldo:
                print(f'Saque NEGADO de R${valor:,.2f} na conta {self.__id}: SALDO INSUFICIENTE')
            else:
                self.__saldo -= valor
                print(f'Saque de R${valor:,.2f} autorizado na conta {self.__id}')
        else:
            print(f'Senha não confere.Saque não autorizado.')



    @property
    def nome(self):
        return self._titular


    @nome.setter
    def nome(self, novonome):
        chave = self.pede_senha()

        if self.validar_senha(chave):
            if len(novonome) >= 5:
                self._titular = novonome

        else:
            print("senha não confere. Não posso alterar o nome.")






