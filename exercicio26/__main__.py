from rich import inspect
from funcionarios import *



def main():
    f1 = FuncionarioHoralista('Paulo', 12, 200)
    f1.calcular_salario()
    f1.analisar_salario()
    inspect(f1)


if __name__ == '__main__':
    main()