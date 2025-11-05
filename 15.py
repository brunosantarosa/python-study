# Escreva um programa que pergunte a quantidade de km percorridos por um carro alugado
# e a quantidade de dias pelos quais ele foi alugado, calcule o preço a pagar, sabendo
# que o carro custa 60 reais por dia e 0,15 centavos por km rodado

percorridos = int(input('Quantos kms percorridos? '))
aluguel_dias = int(input('Quantos dias de aluguel? '))

aluguel_por_dia = 60
km_rodado = 0.15

custo_total = (60 * aluguel_dias) + (percorridos * 0.15)

print(f'O total a pagar é de R${custo_total}')




