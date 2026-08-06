from programação_orientada_objeto.exercicio23.codigo import *



def main():
    q1 = Quadrado(5)
    c1 = Circulo(5)

    print(f'perimetro: {q1.perimetro()}')
    print(f'Area: {q1.area()}')
    print("-"*40)
    print(f'perimetro: {c1.perimetro()}')
    print(f'Area: {c1.area()}')


if __name__ =='__main__':
    main()
