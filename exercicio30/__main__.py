from programação_orientada_objeto.exercicio30.ex30 import *

def main():
    c = Credencial()
    c.senha = 'Cev!@'
    print(c.senha)

    c.validar('teste123')

if __name__ == '__main__':
    main()