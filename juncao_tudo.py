#Junção de tudo o que estudei até agora(if, elif, else, for, while, f-string, input)
#O Simulador de Caixa Eletrônico Simplificado

nome_usuario = input("Digite o seu nome de usuário: ")
salario = float(input("Digite o seu salário inicial: "))

escolha = 0
print(f"Olá, {nome_usuario}, seja bem vindo(a) ao nosso caixa eletrônico!")

while escolha < 3:
    escolha = int(input("Digite quais das opções você deseja: 1-Depositar, 2-Sacar, 3-Sair:"))
    if escolha == 1:
        print("Você escolheu a opção 1: Depositar")
        deposito = float(input("Digite o seu depósito: "))
        salario += deposito
        print(f"Seu saldo totar ficou em R${salario}")
        
    elif escolha == 2:
        print("Você escolheu a segunda opção: Sacar")
        saque = float(input("Digite o quanto deseja sacar: "))
        if saque <= salario:
            salario -= saque
            print(f"O seu saque foi de R${saque}. Dinheiro restante na conta: {salario}")
        else:
            print("Saldo insuficiente.")
    elif escolha == 3:
        print("Você escolheu sair")
    else:
        print("ERRO")