#Como fariamos para verificar se cada email em tentativas esta em cadastrados? Se ele for um Email novo cadastre ele 
#na variavel cadastrados

cadastrados = {"ana@email.com", "joao@email.com", "maria@email.com"}
tentativas = ["joao@email.com", "pedro@email.com", "ana@email.com", "lucas@email.com"]

print(cadastrados)
for i in tentativas:
    if i in cadastrados:
        print(f"O email {i} já esta cadastrado")
    else:
        cadastrados.add(i)
        print(f"O email {i} foi cadastrado")
print(cadastrados)
