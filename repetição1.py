print("\nCADASTRO DE USUÁRIO")
usuario_cadastrado = input ("Crie seu nome de usuário:").strip().lower() #strip() remove espaços em branco no início e no fim da string #lower() transforma todas as letras em minusculas 
senha_cadastrada = input("Crie uma senha de usuário: ").strip()

print("\nUsuário cadastrado com sucesso!\n")

while True: 
    senha_cadastrada = input("Crie uma senha de usuário: ").strip()

    if len(senha_cadastrada) <= 8:
        print("\nUsuário cadastrado com sucesso!\n")
        break
    else:
        print("Senha muito longa! Digite uma senha com até 8 caracteres.\n")


print("\n---LOGIN---\n")
# Inicia um loop que vai se repetir enquanto a condição for verdadeira
while True: #True é uma condição booleana que é sempre verdadeira, logo esse loop será infinito
    print("---LOGIN---")
    nome = input("Usuário: ")
    senha = input("Senha: ")

    #Condição que faz uma comparação para verificar se ambas condições são verdadeiras
    if nome == usuario_cadastrado and senha == senha_cadastrada:
        print(f"Login realizado com sucesso!\n Bem vindo(a) {nome}.")
        break #Comando que interrompe imediatamente o loop
    else: 
        print("Usuário ou senhaincorreta! Tente novamente... ")

