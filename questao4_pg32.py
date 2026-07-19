print("Conte quantas vezes foi escrita a palavra 'otimo' ")
print("regular e bom")

lista = []
x = int(input(" Digite : "))
otimo = 0
bom = 0
regular = 0
for i in range(x):
    opcao = input(" digite aqui : ")
    lista.append(opcao)
    if opcao == "otimo":
        otimo = otimo + 1

    elif opcao == "bom": 
        bom = bom + 1

    elif opcao == "regular":
        regular = regular + 1
print("Lista completa : ", lista) 
print("\nA quantidade de vez que OTIMO foi degitado é : ", otimo)  
print("\nA quantidade de vez que BOM foi degitado é : ", bom)
print("A quantidade de vez que REGULAR foi degitado é : ", regular) 

        
