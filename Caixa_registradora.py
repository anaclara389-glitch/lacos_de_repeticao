# sistema de caixa registradora, 
# mas desta vez o laço vai depender diretamente do valor digitado.

preco = -1
total = 0
while preco != 0:
    preco = float(input("Digite o preço: "))
    if preco > 0:
        total = total + preco
print(f"O total da sua compra foi: {total:.2f}")