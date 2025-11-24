nomes = []

while True:
    n = input("Informe o nome do aluno (ou 'sair' para encerrar):")
    if n.lower()== "sair":
      print("Encerrando o programa!")
      break
    aluno.append(nome)

print(f"Lista de alunos cadastrados: {len(aluno)}")
print(f"Lista de alunos: {aluno}")