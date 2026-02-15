#Exercício 3: O else no Login
lista_negra = ["Voldemort", "Coringa", "Lex Luthor"]
usuario = "Batman"

for vilao in lista_negra:
    if vilao == "Batman":
        break
else:
    print("Acesso liberado!")