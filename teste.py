'''numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]

for n in numeros:
    if n == 5:
        print("Encontrei o 5! Parando o loop...")
        break
    print(f"Lendo o número: {n}")'''
#outro exemplo
'''estoque = ["teclado", "mouse", "monitor_com_defeito", "caixa_som", "webcam"]

for produto in estoque:
    if produto == "monitor_com_defeito":
        print(f"ALERTA: Encontrado {produto}. Parando a linha de produção!")
        break
    print(f"Produto {produto} verificado e aprovado.")'''

'''i = 0
while i < 5:
    i += 1
    if i % 2 == 0: # Se o número for par
        continue   # Pule o print abaixo e volte ao início
    
    print(f"O número {i} é ímpar.")'''
    
'''numero_procurado = 99
i = 0
print("--- Iniciando busca ---")
while i < 5:
    if i == numero_procurado:
        print(f"Encontrei o {numero_procurado}!")
        break # O break impede o 'else' de rodar
    i += 1
else:
    # Só roda se o 'while' for até o fim (i chegar a 5)
    print("Percorri tudo e não encontrei o número.")
print("--- Fim do programa ---")'''

'''for i in range(0, 11, 2):
    print(i)'''
