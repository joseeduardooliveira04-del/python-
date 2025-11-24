meses = ("Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro")

while True:
    numero = int(input("Digite um mês do ano (ou '0' pra sair): "))

    if numero >= 1 and numero<= 12:
        print("O mês correspondente é: (meses{numero -1})")
        break
    elif numero == 0:
        print("Programa encerrado.")
        break
