lista = ["camarão", [25,43,33], "meu cerebro", 10, (55, 12, 15)]

#faça o seguinte:

#printar o item na posição 2 do item na posição 1 da lista

#fazer o calculo do item na posição 0 do item na posição 4 na lista 
# -(menos) o item na posição 1 do item na posição 1 na lista

#Desafio: pegar o item na posição 1 e transformalo em uma variavel tupla

print(lista[1][2])
print(lista[4][0] - lista[1][1])

tupla = tuple(lista[1])

print(type(tupla))