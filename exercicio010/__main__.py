from programação_orientada_objeto.exercicio010.ex010 import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("pedro", 'matematica', 9.5)
    av1.nota(7.4)
    print(f"{av1.nome} tirou  {av1.nota()} em {av1.diciplina}")
    inspect(av1, private=True)

if __name__ == '__main__':
    main()