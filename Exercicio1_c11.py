#Exercicio 1

nome = input('Digite seu primeiro nome: ')
nome2 = input('Digite seu sobrenome: ')

print('Digite 1 para ver seu nome com todas as letras maiusculas')

print('Digite 2 para ver seu nome com todas as letras minusculas')

print('Digite 3 para ver quantas letras ao todo tem seu nome')

print('Digite 4 para ver como seria seu nome se trocassemos seu ultimo nome para "do Inatel"')

num = int(input('Numero: '))

if num == 1:
    print(nome.upper() + ' ' + nome2.upper())

if num == 2:
    print(nome.lower() + ' ' + nome2.lower())

if num == 3:
    print(len(nome) + len(nome2))

if num == 4:
    print(nome + nome2.replace(nome2,' do Inatel'))
