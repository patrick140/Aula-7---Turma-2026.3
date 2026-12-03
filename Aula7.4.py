#O que diferencia o set de dicionario é o tratamento de seus valores
#Se o valor vier como (<chave/key>:<valor>) a variavel é DICIOANRIO caso não ela
#é uma variavel SET
dicionario = {"nome":"patrick", "idade": 20}

#Para chamar o valor dentro de um dicionario temos que chamar a CHAVE/KEY dele
print(dicionario["nome"])

#Para trocar o valor de uma chave/key nos chamamos e redeclaramos ela com o valor novo
dicionario["nome"] = "joão"
print(dicionario["nome"])

#Para adicionar uma chave/key nova com um valor simplesmente chamamos o dicionario com-
#o nome da chave que queremos criar e declaramos o seu valor
#Se a chave NÃO EXISTIR ela é AUTOMATICAMENTE CRIADA no dicionario
print(dicionario)
dicionario["cidade"] = "Rio de Janeiro"
print(dicionario)

#Comando .update({<chave>: <valor>, <chave>: <valor>}) é utilizado 
#para adicionar varias chaves e valores de uma só vez.
dicionario.update({"Telefone": 21999999999, "Email": "patrick.araujo@rj.senac.br"})

#.keys() retornara as CHAVES/KEYS do dicionario somente
print(dicionario.keys())

#.values() retornara os VALORES do dicionario somente
print(dicionario.values())

#.items() retornara as CHAVES/KEYS e os VALORES juntos
print(dicionario.items())

#.setdefault(<chave/key>, <valor>) retorna a chave especificada caso a chave/key
#NÃO EXISTIR ele automaticamente criara a chave com o valor indicado
print(dicionario.setdefault("nota", 0))

#a Variavel NovoDicionario exemplo sera criada com os valores da variavel dicionario
#(o dicionario em si) E TAMBEM com a chave extra colocada depois do simbolo |
NovoDicionario = dicionario | {"Time Favorito" : "Manchester United"}
print(NovoDicionario)

#Comando .pop(<chave/key>) remove a CHAVE/KEY e seu VALOR com retorno para o VALOR 
#reutilizado
print(dicionario.pop("Email"))

#O comando .pop(<chave/key>, <valor>) removera a chave/key e o seu valor e caso a 
#chave NÃO EXISTA ele retornara o VALOR INDICADO no comando ao inves de retornar nada
print(dicionario.pop("Aprovado", "Não encontrado"))

#comando .popitem() removera a ULTIMA CHAVE/KEY e seu VALOR adicionados
#ao dicionario retornando AMBOS a chave/key e seu valor
print(dicionario.popitem())

#comando del <variavel dicionario>[<chave>] removera a chave/key e seu valor do dicionario
#e NÃO retornara nenhum valor
del dicionario["cidade"]
print(dicionario)

#Comando .clear() ira excluir TUDO do dicionario e retornara ele VAZIO
dicionario.clear()
print(dicionario)