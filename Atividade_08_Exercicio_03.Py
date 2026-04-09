import os
from fractions import Fraction
 
# Declaração de valores:
dir: str = '/tmp/exercicios/atividade08/'
arq: str = 'ex03.txt'
 
# Início
 
def calcula_fatorial(n: int) -> int:
    fatorial: int = 1
    for i in range(1, n + 1):
        fatorial = fatorial * i
    return fatorial
 
 
def calcula_divisao(numerador: int, denominador: int) -> Fraction:
    return Fraction(numerador, denominador)
 
 
def grava(termos: list, resultado: Fraction):
    f: str = dir + arq
    if os.path.exists(dir) and os.path.isdir(dir):
        with open(f, "w") as arq_file:
            arq_file.write("Termos do somatório:\n")
            for i, termo in termos:
                arq_file.write(f"Termo {i}: 1/{calcula_fatorial(i)} = {termo}\n")
            arq_file.write("\n")
            arq_file.write(f"Resultado final (fracao): {resultado}\n")
            arq_file.write(f"Resultado final (decimal): {float(resultado):.2f}\n")
        print("Arquivo gravado com sucesso:", f)
    else:
        print("Diretório inválido:", dir)
 
 
def main():
    X: int = int(input("Digite um valor inteiro: "))
 
    if X <= 0:
        print("Digite um valor maior que 0")
        return
 
    Aumento: Fraction = Fraction(0, 1)
    termos: list = []
 
    for i in range(1, X + 1):
        fatorial = calcula_fatorial(i)
        termo = calcula_divisao(1, fatorial)
        Aumento = Aumento + termo
        termos.append((i, termo))
 
    grava(termos, Aumento)
 
    print("Resultado:", Aumento)
    print(f"Forma decimal: {float(Aumento):.2f}")
 
 
if __name__ == "__main__":
    main()
 
# Fim