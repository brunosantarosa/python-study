# Escreva um programa que leia um valor em metros e o exiba convertido em cm e km

metros = float(input('Digite quantos metros: '))
centimetros = metros * 100
milimetros = metros * 1000

print('Existe {} centimetros em {} metros\nExiste {} milimetros em {} metros'.format(centimetros,metros,milimetros,metros))
