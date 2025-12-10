n1 = float(input("Preço das compras: R$ "))
print(''' FORMAS DE PAGAMENTO
[1] a vista dinheiro
[2] a vista cartão
[3] 2x no cartão
[4] 3x ou mais no cartão ''')
Escolha = int(input("Qual é a opção da compra? "))
if Escolha == 1:
    d = n1-(n1*10 / 100)
    print("Sua compra de R${:.2f} vai custar R${:.2f} no final.".format(n1,d))
elif Escolha == 2:
    D = n1-(n1*5 / 100)
    print("Sua compra de R${:.2f} vai custar R${:.2f} no final.".format(n1,D))
elif Escolha == 3:
    total = n1
    parcela = total/2
    print("Sua compra será parcelada em R${}x de R${:.2f}".format(parcela,n1))
elif Escolha == 4:
    total = n1 +(n1 * 20 / 100)
    totaparc = int(input("Quantas parcelas?"))
    parcela = total/totaparc
    print("Sua compra será parecelada em {}x de R${:.2f}".format(totaparc,parcela))
    print("Sua compra de R${:.2f} vai custar R${:.2f} no final.".format(n1,total))