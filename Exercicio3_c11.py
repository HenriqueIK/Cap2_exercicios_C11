#Exercicio3

nome = input('Digite o seu nome: ')

s = input('Digite o seu sexo, M(homem) ou F (mulher): ')

while (s != 'M' and s!= 'F'):
    s = input('Entre com um sexo valido: ')

if s == 'M':
    print('Ola senhor', nome, 'voce eh um homem')
else:
    print('Ola senhora', nome, 'voce eh uma mulher')