from rich import print
from time import sleep
class Livro:
    def __init__(self,nome,paginas):
        self.nome = nome
        self.total_paginas = paginas
        self.pagina_atual = 1

        print(f":open_book: [blue]Você acabou de abrir o livro [red]{self.nome}[/] que tem [green]{self.total_paginas} páginas[/] no total. Você agora está na [yellow]pagina {self.pagina_atual}[/][/blue]")
              

    def avancar_paginas(self, qtd = 1):
            cont =0
            for pg in range(0,qtd,1):
                if not self.fim_do_livro():
                    self.pagina_atual += 1
                    print(f'Pág{self.pagina_atual} :arrow_forward:',end='')
                    cont +=1
                    sleep(0.2)
            print(f'[blue]Você avançou {cont} agora está na [yellow]pagina {self.pagina_atual}[/][/blue]')
            if self.fim_do_livro():
                print(f':closed_book: [red]Você chegou ao final do livro {self.nome}[/red]')


    def fim_do_livro(self) -> bool:
        return True if self.pagina_atual == self.total_paginas else False


l1 = Livro("10 coisas que eu aprendi", 20)
l1.avancar_paginas(5)
l1.avancar_paginas(30)
