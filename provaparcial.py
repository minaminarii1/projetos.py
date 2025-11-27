print ("== Seja bem-vindo à nossa loja! ==")
nomeProduto = input("Informe o nome do produto escolhido: ")
valorProduto = int(input("Informe o valor do produto: "))
print (" \n == Escolha uma forma de pagamento ==")
print (" 1 - À vista dinheiro/pix: 10% de desconto.")
print (" 2 - À vista no cartão: 5% de desconto.")
print (" 3 - Em até 2x no cartão de crédito: preço normal.")
print (" 4 - 3x ou mais no cartão: 20% de juros.")
pagamento = input ("Como prefere pagar?: ")

if pagamento == "1":
    Total = (valorProduto * 0.9 )
    print("\n O total é: R$", Total)

elif pagamento == "2":
    Total = (valorProduto * 0.95)
    print("\n O total é: R$", Total)

elif pagamento == "3":
    Total = valorProduto
    print("\n O total é: R$", Total)

elif pagamento == "4":
     Total = (valorProduto * 1.20)
     print("\n O total é: R$", Total)

else:
    print("Por favor, escolha uma forma de pagamento válida.")

    