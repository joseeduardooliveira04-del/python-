nomes = ("ana", "breno", "carlos", "daniela", "enzo")

nomes = ()#tupl vazia

print("==== LISTA DE NOMES ====")
#print(nomes) mostra tupla com os nomes

#Estrutura de repetição que vai rodar 5 vezes pedindo nomes
for i in range(5):
    nome = input("Digite o {i+1}° nome: ")
nomes += (nome, ) #Adiciona os nomes informados pelo usuário à tupla

print(f"Nomes cadastrados: {nomes}")    
print(f"Primeiro nome - {nomes[0]}")
print(f"Último nome - {nomes[-1]}")
print(f"A quantidade total de nomes é: {len(nomes)}")
