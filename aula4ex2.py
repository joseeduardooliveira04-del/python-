nome  = input("Informe o nome do aluno: ")
nota = float(input("Digite a nota do aluno: "))
comportamento = input("Digite o comportamento do aluno: (bom, reular, ruim): ")

if nota >= 7:
    if comportamento == "bom":
        print(f"{nome}, aprovado com mérito!")
    elif comportamento == "regular":
        print(f"{nome}, aprovado!")
    elif comoportamento == "ruim":
        print(f"{nome}, aprovado mas com observações!")
    else: 
        print("Comportamento inválido! Digite: bom, regular ou ruim.")
else:
    if comportamento == "bom":
        print(f"{nome}, reprovado mas com chance de melhoria.")
    elif comportamento  == "ruim":
        print(f"{nome}, reprovado por nota e comportamneto.")
    else:
        print(f"{nome}, reprovado!")