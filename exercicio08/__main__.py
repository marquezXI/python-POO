from ex08 import *

def main():
    c1 = ContaBancaria(111,'maria',5_000)
    c1.depositar(1_000)
    c1.titular = 'pedro'
    print(c1)

if __name__ == '__main__':
    main()