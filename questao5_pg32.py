print("Programa faz média de distancia por velocidade")
print("Pergunta se deseja ccontinua faendo perguntas ")

while True:
    distancia = int(input("Qual é a distancia  "))
    velocidade = int(input("Qual velocidade : "))
    media = distancia / velocidade

    print(f"filho de deus, vc levou : {media} horas para percorrer só : {distancia} km ")

    continuar = input("posso continuar fazendo pergunntas ao senhor? : ")
    
    if continuar == "não":
        print("o senhor foi retirado do sistema ") 
        break