from abc import ABC, abstractmethod
from datetime import date

class Pessoa(ABC):
    def __init__(self, nome, nasc):
        self._nome = nome
        self._nascimento = None
        self.nascimento = nasc

    @property
    def nascimento(self):
        return self._nascimento

    @nascimento.setter
    def nascimento(self, ano):
        if 1900 <= ano <= date.today().year:
            self._nascimento = ano
        else:
            raise ValueError(F'Ano {ano} é invalido.')


    @property
    def idade(self):
        return date.today().year - self._nascimento

    @idade.setter
    def idade(self,valor):
        raise PermissionError("Vocẽ não pode alterar a idade.Mude o ano de nascimento.")



class Aluno(Pessoa):

    cursos_oficiais = ['ADM', 'ADS', 'ENG', 'CONT']

    def __init__(self, nome:str, nasc:int, curso:str):
        super().__init__( nome, nasc)
        self._curso = None
        self.curso = curso


    @property
    def curso(self):
        return self._curso


    @curso.setter
    def curso(self, curso):
        if curso in Aluno.cursos_oficiais:
            self._curso = curso
        else:
            self._curso = None
            raise ValueError(f'O curso {curso} não esta na lista de curso oficiais.')


    def add_curso(self, curso:str):
        curso = curso.strip().upper()
        if curso in Aluno.cursos_oficiais:
            raise ValueError(f'Nome {curso} esta fora do padrão de curso.')
        else:
            if 3  <= len(curso) <= 5:
                Aluno.cursos_oficiais.append(curso)
            else:
                raise ValueError(f'Nome {curso} esta fora do padrão de curso.')



