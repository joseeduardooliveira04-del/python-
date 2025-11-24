#Simulador de Empréstimo Bancário

print("=== SISTEMA DE ANÁSE DE CRÉDITO ===")

#Solicitação de entradas que serão armazenadas nas variáveis
nome = input("Nome do Cliente: ")
renda = float(input("Informe a renda mensal do cliente: R$"))
valor_pedido = float(input("Informe o valor do empréstimo desejado: R$"))
parcelas = int(input("Informe o número de parcelas: "))
historico = input("Possui nome sujo? (Sim/Não): ")

#Cãculo do valor da parcela
valor_parcela = valor_pedido/parcelas


#Exibe um resumo inicial do cliente
print(f"\nCliente: {nome}")
print(f"Valor do emrpréstimo: R$ {valor_pedido:.2f}")
print(f"Parcelas: {parcelas}x de R$ {valor_parcela:.2f}")

#Verifica primeiro se o nome está limpo
if historico == "sim":
    print("Empréstimo NEGADO! Nome com restrição.")
else:
    #Verifica se a parcela não ultrapassa 30% da renda
    if valor_pedido > renda*0.3:
        print("Empréstimo NEGADO! Parcelas comprometem mais de 30% da renda.")
    else:
        #Verificao valor dp empréstimo em relação à renda
        if valor_pedido > renda*20: 
            print("Empréstimo NEGADO! Valor solicitado muito alto para renda informada.")
        elif renda >= 5000 and valor_pedido <= 10000:
            print("Empréstimo APROVADO com taxa reduzida! Cliente perfil premium.")
        elif renda >= 3000 and renda < 5000:
            print("Empréstimo APROVADO com taxa padrão.")
        else:
            print("Empréstimo APROVADO com taxa elevada (cliente de risco).")

print("\n=== ANÁLISE CONCLUÍDA ===")            

