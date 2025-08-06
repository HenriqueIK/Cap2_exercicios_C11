#Exercicio 5

num = int(input('Digite um numero entre 1000 a 9999: '))

while (1000 > num or num > 9999):
    num = int(input('Digite um numero valido entre 1000 a 9999: '))

print('Digite 1 para ver o numero da unidade')

print('Digite 2 para ver o numero da dezena')

print('Digite 3 para ver o numero da centena')

print('Digite 4 para ver o numero do milhar')

num2 = int(input('Opcao: '))

string = str(num) #Convertendo o numero inicial em uma string

if num2 == 1:
    print('Unidade:', string[3])
if num2 == 2:
    print('Dezena:', string[2])
if num2 == 3:
    print('Centena:', string[1])
if num2 == 4:
    print('Milhar:', string[0])