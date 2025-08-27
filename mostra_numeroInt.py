#Um programa que lê um número decimai e mostra a porção inteira
#Renato Oliveira & Gustavo santos 
#Data 26/08/2025




import math  #biblioteca
n= float(input("Digite um número")) #criando uma variável para receber um número
resultado = math.trunc(n) #Variável para receber a biblioteca trunc

print("Número original:", n) #Exibindo o número original
print("Número inteiro: ", resultado) #Exibindo o número inteiro
