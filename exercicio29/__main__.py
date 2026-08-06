
from programação_orientada_objeto.exercicio29.ex29 import *


def main():
    meudiario = Diario('Cev!@')
    meudiario.escrever("Essa é a primeira mensagem")
    meudiario.escrever("estou aprendendo python")
    meudiario.senha = ('Cev!@', 'coisa123')
    try:
        meudiario.ler('coisa123')
    except Exception as e:
        print(f'[red]ERRO: {e}')



if __name__ == '__main__':
    main()