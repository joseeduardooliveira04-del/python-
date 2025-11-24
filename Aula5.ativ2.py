nomes = []
salarios = []

while True:
    nome = input("Digite o nome do funcionário (ou 'sair' para encerrar): ")

    if nome == "sair":
        print("Encerrando o programa!")
        break
    nomes.append(nome)

    salario = float(input("Digite o salário do funcionário: R$ "))
    
    salarios.append(salario)
    

# Mostrar resultados
print(f"\nTotal de funcionários cadastrados é: {len(nomes)}")

if len(salarios) > 0:
    media = sum(salarios) / len(salarios)
    print(f"Média salarial: R$ {media:.2f}")
    print(f"Maior salário: R$ {max(salarios):.2f}")
    print(f"Menor salário: R$ {min(salarios):.2f}")
else:
    print("Nenhum salário foi cadastrado.")