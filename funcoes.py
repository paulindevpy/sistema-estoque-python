def cadastrar_produto(produtos):    #CADASTRO DE PRODUTOS 
  nome = input("Digite o nome do produto : ")
  quantidade = int(input("Digite a quant : "))
  price = float(input("Digite o preço: "))
  produto = {"NOME": nome , "QUANTIDADE": quantidade, "PRECO": price} #LAÇO
  produtos.append(produto) #APPEND GRAVA O PRODUTO


# LISTAR PRODUTOS
def listar_produtos(produtos):
    print("LISTA DE PRODUTOS: ")

    for indice, produto in enumerate(produtos):
      print(indice +1, "-" , produto["NOME"], "|", produto["QUANTIDADE"], "unidades | R$", produto["PRECO"])
    if produtos == [0]:  
      print("LISTA VAZIA")

# FUNÇÃO DELETAR PRODUTO
def del_produto(produtos):
   print("LISTA DE PRODUTOS ABAIXO: ")
   
#indice manda numero 0,1,2 ...
   for indice, produto in enumerate(produtos):
    print(indice, "DELETAR " ": " ,produto)
# ADICIONAMOS INPUT PARA ESCOLHA, COLOCAMOS POP P/ REMOVER E CONFIRMAMOS COM PRINT
   numero = int(input("Digite o número do produto: "))
   produtos.pop(numero)  #POP REMOVE QUANDO ESCOLHE O PRODUTO
   print("Produto REMOVIDO", produtos)


   # BUSCAR PRODUTOS 
def buscar_produtos(produtos):
   nome = input("Digite o nome do PRODUTO :")
   encontrado = False #SE O PRODUTO NÃO EXISTIR o print volta como inexistente (if not encontrado:)
   
   for produto in produtos:
     if produto["NOME"] == nome:
       print("PRODUTO ENCONTRADO", nome)
       print(produto)
       encontrado = True  #SE FOR VERDADEIRO a variavel (encontrado = True, manda o print PRODUTO ENCONTRADO)
     if not encontrado:
       print("PRODUTO NÃO EXISTE :(" , nome)
   
# SALVAR FUNÇÕES ACESSADAS
def salvar_produtos(produtos):
    with open("produtos.txt", "w") as arquivo:
        arquivo.write(str(produtos))


# CARREGAR ARQUIVO
def carregar_produtos():
 try: 
      with open("produtos.txt" , "r") as arquivo:
       conteudo = arquivo.read()
      return eval(conteudo)
 except:
    return []
