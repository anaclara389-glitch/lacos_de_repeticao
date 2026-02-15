valor_c = float(input("Digite o valor da casa: "))
salario = float(input("Digite o seu salário: "))
anos_pagamento = float(input("Digite por quantos anos você pretende pagar a casa: "))

prestacao = valor_c / (anos_pagamento * 12)
porcentagem = salario * 0.3
if prestacao <= porcentagem:
    print(f"Empréstimo aprovado! Sua prestação será de R$ {prestacao:.2f}")
else:
    print(f"Empréstimo negado! A sua prestação de R$ {prestacao:.2f} excede 30% de seu salário!")