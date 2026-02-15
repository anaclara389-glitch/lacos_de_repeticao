#O Porteiro Digital
senha = "Python123"
tentativas = 0
senha_usuario = ""

while senha_usuario != senha and tentativas < 3:
    senha_usuario = input("Digite a senha: ")
    tentativas += 1
    if senha_usuario == senha:
        print("Acesso liberado")
    else:
        print("Acesso negado")
    if tentativas >= 3 and senha_usuario != senha:
        print("Acesso bloqueado! Muitas tetativas")
        