#Crie uma lista com:
#A palavra "SENAC"
#O numero 15
#O numero 5.55
#O calculo 20 - 12

#com ela criada faça:

#print do item na posição 0
#Calculo do item na posição 2 * o item na posição 1
#Resultado do calculo anterior - o item na posição 3
#Desafio: Utilizar o for para printar cada letra da palavra SENAC na lista

lista = ["SENAC", 15, 5.55, 20-12]

print(lista[0])
print(lista[2] * lista[1])
print(lista[2] * lista[1] - lista[3])

for i in lista[0]:
    print(i)

lista.append("FINAL")

print(lista)

lista.insert(3, 25)

print(lista)

lista2 = ["Novo começo", "meio", "fim"]

lista.extend(lista2)

print(lista)



