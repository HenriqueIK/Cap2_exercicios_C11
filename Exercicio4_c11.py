#Exercicio4

distancia = float(input('Digite a distancia(em Km) que o(a) senhor(a) vai viajar: '))

if distancia <= 200:
    print('O preco da viagem sera:', distancia*0.5, 'reais')
else:
    print('O preco da viagem sera:', distancia*0.45, 'reais')