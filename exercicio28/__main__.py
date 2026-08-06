from programação_orientada_objeto.exercicio28.ex028 import Termostato

def main():
    t = Termostato()

    try:
        t.temperatura = 25.3
    except Exception as e:
        print(f"Houve um problema: {e}")

    print(f'a temperatura atual é de {t.ftemperatura}')

if __name__ == '__main__':
    main()