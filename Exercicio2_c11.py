#Exercicio2

num = int(input('Digite o numero que queira saber a tabuada: '))

num2 = int(input('Digite o tamanho da tabuada: '))

for i in range (1, num2 + 1):
    print(num, " x ", i, " = ", num*i)
