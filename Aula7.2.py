#é possível colocar uma lista, tupla o u qualquer outra varivel composta dentro
#de uma lista, indicado pelo seu simbolo ([] para lista, () para tupla, etc..)
lista = [1, "bolo", (1, 2, 3)]
#para trabalhar com um item de uma variavel composta dentro de uma lista
#primeiro você tem que chamar a posição da variavel dentro da lista e então
#fazer chamada da posição do item na varivel, neste exemplo:
#primeiro chamado a posição da tupla [2] depois chamado o item na posição 1
#dentro dela [1]
print(lista[2][1]) 
#O .pop() neste caso vai tirar a tupla de dentro da lista e colocar cada item 
#dela separadamente de volta a lista
lista.extend(lista.pop(2))

print(lista)