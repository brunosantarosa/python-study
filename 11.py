# Faça um programa que leia a largura e a altura de uma parede em metros
# calcule a area e a quantidade de tinta necessaria para pinta-la
# Sabendo que cada litro de tinta, pinta uma area de 2m quadrados


largura = float(input('Qual a largura da parede: '))
altura = float(input('Qual a altura da parede: '))
area = largura * altura
tinta = area / 2


print(f'Sua parede tem a dimensão de {largura}x{altura} e sua área é de {area} metros quadrados.')
print(f'Para pintar essa parede, voce precisara de {tinta:.2f} de tinta.')