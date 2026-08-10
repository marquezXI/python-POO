from classes import Cliente, Endereco



cliente1 = Cliente('Luiz',  32)
cliente1.inserir_endereco('belo Horizonete','mg')
print(cliente1.nome)
cliente1.lista_enderecos()
del cliente1
print()

cliente2 = Cliente('marcos',42)
cliente2.inserir_endereco('salvador','BA')
print(cliente2.nome)
cliente2.lista_enderecos()
del cliente2
print()

print('##############################################################################')