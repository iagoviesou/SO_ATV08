import os
#Declaração de valores:
Contador: int = 0
X: int = 0

#Inicio

def grava(valores,menor,maior):
    dir: str = '/tmp/exercicios/atividade08/'
    arq: str = 'ex38.txt'
    f: str = dir +'/'+arq

    if os.path.exists(dir) and os.path.isdir(dir):
        with open(f, "w") as arq_file: 
            arq_file.write("valores inseridos:\n")
            for i in valores:
                arq_file.write(str(i)+"\n")
            arq_file.write("\n")
            arq_file.write("Maior valor: " + str(maior) + "\n")
            arq_file.write("Menor valor: " + str(menor) + "\n")
    else:
        print("Diretório inválido")


def maior_menor(X,menor,maior):
    global Contador
    if Contador == 0:
        menor = X
        maior = X
    else:
        if X < menor:
            menor = X
        if X > maior:
            maior = X
    return menor, maior
        

def main():
    global Contador
    menor: int = 0
    maior: int = 0
    valores = []

    while Contador < 100:
        X=int(input("Ins1ra um valor inteiro positivo:"))
        if X <= 0:
            print("O valor inserido é invalido")
        else:
            valores.append(X)
            menor, maior = maior_menor(X,menor,maior)
            Contador=Contador+1
    grava(valores,menor,maior)
    print("O número maior é:",maior," O número menor é:", menor)


if __name__ == "__main__":  
    main()

#Fim