# faça um d que leia o salario de um funcionario e mostra seu novo salario com 15% de aumento

salario = float(input('qual o seu salario?  '))
aumento = int(input('Quanl a porcentagem que gostaria de ganhar de aumento?  '))
salario_aumentado = (salario * aumento / 100) + salario

print('um funcionario que ganhava {}, com {}% de aumento\nPassa a ganhar {}'.format(salario,aumento,salario_aumentado)  )



