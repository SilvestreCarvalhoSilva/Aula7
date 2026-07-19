print("Escreva um programa que leia um número inteiro positivo (n>1) ")
print("e imprima os seus divisores. ")

numero = int(input("Digite : "))

laco = 1
while laco <= numero:
    if numero % laco == 0:
        print(laco)
    laco += 1    