#Exercicio 6

import math

num = float(input('Digite um numero decimal: '))

print('Digite 1 para ver a raiz quadrada do numero decimal')

print('Digite 2 para ver a funcao teto do numero decimal')

print('Digite 3 para ver a funcao chao do numero decimal')

print('Digite 4 para ver a parte inteira do numero decimal')

num2 = int(input('Opcao: '))

if num2 == 1:
    print('Raiz:', math.sqrt(num))

if num2 == 2:
    print('Funcao teto:', math.ceil(num))

if num2 == 3:
    print('Funcao chao:', math.floor(num))

if num2 == 4:
    print('Parte inteira:', math.trunc(num))
