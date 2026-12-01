Set = {1, 2, 3}
#.add(elemento) simplesmente adiciona o elemento ao set caso ele não exista
Set.add(4)
print(Set)
#como o valor(elemento) 1 já existe dentro do set o .add() NÃO o adicionara novamente
#Simplesmente não fara nada e o codigo continuara
Set.add(1)
print(Set)
tupla = (8,9,10)
lista = [11,12,13]
#.update([valor, valor]) Adicionara todos os valores de uma vez ao set 
Set.update([5,6,7])
print(Set)
#Listas não pode ser adicionadas como uma lista mas somente seus valores
#Já tuplas podem ser adicionadas como uma tupla inteira ao set
Set.update([tupla], lista)
print(Set)
#.remove(elemento) remove o elemento do set
Set.remove(2)
print(Set)
#Caso o elemento não exista no set ocorrera ERRO
#Set.remove(20)

#.discard(elemento) tambem remove o elemento especificado do set
Set.discard(3)
print(Set)

Set.discard(20)
