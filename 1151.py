#Fibonacci Fácil

n = int(input())

anterior = 0
proximo = 1

for i in range(1, n + 1):
    print(anterior, end="")
    
    soma = anterior + proximo
    anterior = proximo
    proximo = soma

    if (i == n):
        print(end="\n")
    else:
        print(end=" ")