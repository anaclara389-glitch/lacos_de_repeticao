#Exercício 2: O continue na Academia
equipamentos = [10, 15, 30, 5, 25, 12]
soma_total = 0

for peso in equipamentos:
    if peso > 20:
        continue
    
    soma_total += peso
print(soma_total)