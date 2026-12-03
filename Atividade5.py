#Crie um dicionário chamado produto com as chaves abaixo e depois- 
#-mostre cada informação acessando pela chave: 
#"nome" → "Notebook" 
#"preco" → 3500.00 
#"estoque" → 12 
#Então troque:
#"nome" → "Desktop"
#"preço" → "1000000000.00"
#E adicione a chave:
#"Disponivel" → True

produto = {"nome": "Notebook", "preco": 3500.00, "estoque": 12}
print(produto["nome"])
print(produto["preco"])
print(produto["estoque"])

produto["nome"] = "Desktop"
produto["preco"] = 1000000000.00
produto["Disponivel"] = True

print(produto["nome"])
print(produto["preco"])
print(produto["estoque"])
print(produto["Disponivel"])
