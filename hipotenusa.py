#Um programa para cálcular a hipotenusa de um triângulo
#Renato Oliveira & Gustavo santos 
#Data 26/08/2025







import math #Adicionando a biblioteca

cateto1=float(input("Digite o cateto oposto")) #Variáveil para receber o cateto oposto
cateto2=float(input("Digite o cateto adjascente")) #Variáveil para receber o cateto adjascente
hipo= math.hypot(cateto1+cateto2) #variável para receber a biblioteca da hipotenusa

print("A hipotenusa é --> ", hipo)#Exibindo o resultado da hipotenusa