from funcoes import cadastrar_produto, listar_produtos, del_produto, buscar_produtos, carregar_produtos, salvar_produtos
print("""==== SISTEMA DE ESTOQUE ====
      1 - CADASTRAR PRODUTO
      2 - LISTAR PRODUTO
      3 - BUSCAR PRODUTO
      4 - DELETAR PRODUTO
      0 - SAIR """)

# VARIAVEIS QUE VAMOS UTILIZAR AO LONGO DO CODIGO:
op_cadastro = 1
op_listar_produtos = 2
op_buscar_produtos = 3
op_del_produto = 4
sair = 5
rodando = True
produtos = carregar_produtos()

# CRIANDO O LOOP COM WHILE E INTERFERINDO COM VARIAVEL RODANDO, CADASTRO E LISTAGEM DE PRODUTOS
while rodando:
   opcao = int(input("Escolha uma opção: "))
   if opcao == op_cadastro: 
      cadastrar_produto(produtos)
      salvar_produtos(produtos) #ADD PRA SALVAR 
   elif opcao == op_listar_produtos: 
      listar_produtos(produtos)
   elif opcao == op_buscar_produtos:
      buscar_produtos(produtos)
   elif opcao == op_del_produto:
      del_produto(produtos)
      salvar_produtos(produtos)
   elif opcao == sair:
         rodando = False    
         print("SAIR ", sair)
else:
     print("OPÇÃO INVALIDA")
