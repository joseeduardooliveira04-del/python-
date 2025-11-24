meses = ("janeiro", "fevereiro", "março", "abril", "maio", "junho",
         "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")

print("----MESES DO ANO----")

while True:
    numero = int(input("Digite um número entre 1 e 12 para saber o mês correspondente: (Digite -1 para sair)"))
    
    if numero == -1:
        print("Encerrado o sistema!")
        break
    
    if numero >= 1 and numero <= 12:
        print(f"O mês correspondente é: {meses[numero  - 1]}")
    else:
        print("Número invalido! Tente novamente entre 1 e 12...")