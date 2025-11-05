# faça um algoritmo que leia o preço de um produto e mostre seu preço com 5% de desconto

produto = input('Qual o produto?:  ')
preço = float(input('Qual o preço do produto:    '))
desconto = int(input('Desconto Recebido'))
desconto_2 = preço - (preço * desconto / 100)

print(f'O produto {produto} custa {preço}, mas com o desconto da promoção sai por {desconto_2:.2f}')