from programação_orientada_objeto.explicação.otavio_miranda.agregação.__main__ import *



carrinho = CarrinhoDeCompra()


p1 = Produto('Camiseta', 50)
p2 = Produto('Iphone', 10000)
p3 = Produto('Caneca', 10)

carrinho.inserir_produto(p1)
carrinho.inserir_produto(p2)
carrinho.inserir_produto(p3)


carrinho.lista_produto()
print(carrinho.soma_total())


