from programação_orientada_objeto.exercicio32.classe032 import *

def main():
    cc = ContaBancaria(111,'joselindo',10_000, 'meunome')

    print('vou tentar sacar..')
    cc.sacar(500)
    print("Tentando mudar o nome...")

    cc.nome = "maricota"

    print(cc)

if __name__=='__main__':
    main()