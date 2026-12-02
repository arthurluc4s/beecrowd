#Contagem de Dígitos

def conta_digitos(n):
    digits = [0] * 10

    fator = 1
    while fator <= n:
        menor = n % fator 
        atual = (n // fator) % 10
        maior = n // (fator * 10)

        #print(maior, atual, menor)

        for d in range(10):
            qtd = 0
            #Cliclos completos
            if d == 0:
                if maior > 0:
                    #-1 desconta o primeiro zero e os zeros a esquerda
                    qtd += (maior - 1) * fator
            else:
                qtd += maior * fator

            # Ciclos parciais
            if d != 0 or maior > 0:
                if atual > d:
                    qtd += fator
                elif atual == d:
                    qtd += menor + 1

            digits[d] += qtd

        fator *= 10
    
    return digits

while True:
    a, b = map(int, input().split())

    if a == 0 and b == 0:
        break

    #Contagem dos dígitos de 1 até a - 1
    digitos_antes = conta_digitos(a - 1)
    #Contagem dos dígitos de 1 até b
    digitos_depois = conta_digitos(b)

    for i in range(10):
        #Remove da contagem a quantidade que apareceu de 1 até a - 1
        d = digitos_depois[i] - digitos_antes[i]
        if i == 9:
            print(d)
        else:
            print(d, end=" ")