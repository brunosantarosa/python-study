# Faça um programa que leia algo pelo teclado e mostre na tela o seu
# tipo primitivo e todas as informaçoes possíveis sobre ele

variavel = input('Digite algo: ')

print('O tipo primitivo desse valor é ', type(variavel))
print('Só tem espaços?', variavel.isspace())
print('É um número?', variavel.isnumeric())
print('É alfabetico?', variavel.isalpha())
print('É alfanumerico:', variavel.isalnum())
print('Ésta em maiusculas?', variavel.isupper())
print('Esta em minusculas?', variavel.islower())
print('Esta capitalizada?', variavel.capitalize())