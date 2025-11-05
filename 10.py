# crie um programa que leia quanto dinheiro uma pessoa tem
# e mostra quantos dolares pode comprar

money = float(input('Quanto de dinheiro voce tem:  '))
dolar = 5.36
reais = money / dolar

print('Com {} reais, voce pode comprar {:.2f} dolares'.format(money,reais))
