from rich import print

class Diario:

    def __init__(self,senhamestra = 'Cev!@'):
        self.__segredos = []
        self.__senha = senhamestra.strip()

    def escrever(self, msg):
        if isinstance(msg, str) and len(msg) > 0:
            self.__segredos.append(msg.strip())


    def ler(self, senha = None):
        if senha  != self.__senha:
            raise PermissionError('Senha invalida! Vocẽ não pode ler meu diario.')
        else:
            print(f'[green]DIARIO LIBERADO')
            for segredo in self.__segredos:
                print(f'- {segredo}')


    @property
    def senha(self):
        raise PermissionError(f'Ninguém tem permissão de ver a senha')

    @senha.setter
    def senha(self, senhas=("" "")):
        senha_antiga, senha_nova = senhas
        if senha_antiga != self.__senha:
            raise PermissionError(
                "\033[31mSenha errada!\033[0m")
        else:
            self.__senha = senha_nova
