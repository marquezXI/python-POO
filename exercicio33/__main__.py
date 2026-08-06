from programação_orientada_objeto.exercicio33.exercicio33 import *

def main():
    a = Aluno('jonas',2010,'ADM')
    a.add_curso('ADMg')

    print(a.cursos_oficiais)
    print(a.__dict__)


if __name__ == '__main__':
    main()            