#O que diferencia o set de dicionario é o tratamento de seus valores
#Se o valor vier como (<chave/key>:<valor>) a variavel é dicionario caso não ela
#é uma variavel set
dicionario = {"nome":"patrick", "idade": 20}

#.keys() retornara as CHAVES/KEYS do dicionario somente
print(dicionario.keys())

#.values() retornara os VALORES do dicionario somente
print(dicionario.values())

print(dicionario.items())