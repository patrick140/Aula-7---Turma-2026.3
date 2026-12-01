frutas = ["Maçã", "Banana", "Laranja", 10, 5.5]

#para chamar um item da lista o metodo è: <varival lista>[<posição do item>]
print(frutas[3] + frutas[4])
#para chamar um conjunto de itens da lista o metodo é: 
# <varival lista>[<posição inicial>:<posição final>]
#ATENÇÃO: esse metodo sempre trara os itens da posição inicial ate UM ITEM ANTES da-
#posição final
print(frutas[1:5])
#.append(item) adicionara o item AO FINAl da lista
frutas.append("morango")
#.insert(posição, item) adicionara o item na POSIÇÃO INDICADA
frutas.insert(4, 42)
#.extend(lista) adicionara TODOS OS ITENS de uma lista ao FINAL da outra
legumes = ["beterraba", "cenoura", "quiabo", 33, 4/3]
frutas.extend(legumes)
#.remove(<valor>) remove SOMENTE a PRIMEIRA INSTANCIA do valor da lista
frutas.remove("Laranja")
#.pop(<posição>) remove o item na posição indidaca e RETORNA O VALOR
# PARA REAPROVEITO
frutas.pop(1)
#del lista[<posição>] remove o item na posição indicada e NÃO RETORNA 
#NENHUM VALOR
del frutas[0]
#.clear() exclui TODOS os itens da lista retornado ela vazia
frutas.clear()

print(type(frutas))



