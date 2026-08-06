from programação_orientada_objeto.exercicio25.veiculo import *
from rich import print, inspect
from rich.table import Table

def main():
    dist = 7

    viagem = [Moto(dist), Caminhao(dist), Drone(dist)]


    """entrega = Drone(dist)
    print(f'O frete de {type(entrega).__name__} em Km custará {entrega.calc_frete()}')"""

    tabela =  Table(title='Tabela de Fretes')
    tabela.add_column('distância')
    tabela.add_column('tipo')
    tabela.add_column('frete')

    for item in viagem:
        tabela.add_row(f'{dist} Km',f'{type(item).__name__}',f'{item.calc_frete()}')
    print(tabela)
if __name__ == "__main__":
    main()