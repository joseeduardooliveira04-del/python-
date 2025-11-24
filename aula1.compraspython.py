valorCompra = float(input("Digite o valor da compra: "))
if valorCompra > 100:
    desconto = valorCompra*(0.9)
    valorFinal = desconto - valorCompra
    print("O valor total da compra com desconto de 10% é: ",valorFinal)