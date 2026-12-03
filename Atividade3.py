#Como fariamos para remover as duplicatas SEM alterar a lista via um comando?

cidades = ["Rio de Janeiro", "Niterói", "São Paulo", "Rio de Janeiro", "Niterói", 
           "Belo Horizonte", "São Paulo", "Rio de Janeiro"] 

#convertera a lista para SET o que removera as duplicatas
Cidades_unicas = set(cidades)
#Neste caso fara a primeira conversão para SET e removera as duplicatas e depois convertera de volta para lista
Cidades_unicas = list(set(cidades))

print(Cidades_unicas)