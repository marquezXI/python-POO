from personagem import *
from rich import inspect

def main():
    p1 = Guerreiro("magaman",1000)
    p2 = Mago('gandalf',2000)

    p1.atacar(p2,200)
    p2.atacar(p1,200)
    p1.curar()
    p2.curar()

if __name__ == '__main__':
    main()
