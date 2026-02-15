#Exercício 1: O break no Estoque
caixa = ["Livro","Papel", "Lápis", "Caneta", "Bomba", "Caderno", "Borracha"]

for objeto in caixa:
    if objeto == "Bomba":
        print("ALERTA! Bomba encontrada, Parando a leitura imediatamente")
        break
    print(f"Item {objeto}: Aprovado!")