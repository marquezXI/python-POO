from programação_orientada_objeto.herança.ex005.ex005 import Aluno, Professor, Funcionario, Pessoa
from rich import inspect



def main():
    a1 = Aluno("jose", 17, "informatica","T01")
    a1.fazer_aniversario()
    a1.fazer_matricula()
    # inspect(a1, methods=True)

    p1= Professor("sumuel",54, "biologia","mestrado")
    p1.fazer_aniversario()
    p1.dar_aula()
    # inspect(p1,methods=True)

    f1= Funcionario("claudia", 35, "secretaria", "secretaria")
    f1.fazer_aniversario()
    f1.bater_ponto()
    # inspect(f1,methods=True)



if __name__ == "__main__":
    main()