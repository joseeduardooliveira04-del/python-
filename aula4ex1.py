print("==== CADASTRO DE USUÁRIO ====")
usuario_cadastrado = input("Crie um nome de usuário: ")
senha_cadastrada = input("Crie uma senha de usuário: ")

print("\nUsuário cadastrado com sucesso! \nAgora faça login para acessar o sistema.\n")

print("\n==== LOGIN ====")
usuario = input("Digite o nome de usuário: ")
senha = input("Digite a senha: ")

if usuario == usuario_cadastrado and senha == senha_cadastrada:
    print(f"Login realizado com sucesso! \n Seja bem vindo(a){usuario}")

    nivel = int(input("Digite o seu nivel de acesso(1 - Administrador ou 2 - comun): "))

    if nivel == 1:
        print(f"Bem-vindo(a), administrador {usuario}!")
    elif nivel == 2:
        print(f"Bem-vindo(a), usuario {usuario}!")
    else:
        print("Nivel de acesso inválido.")

else: 
 print("Usuário ou senha incorretos.")