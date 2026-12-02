#Encaixa ou Não II

n = int(input())

for _ in range(n):
    a, b = input().split()

    tam_a = len(a)
    tam_b = len(b)

    encaixa = True

    if (tam_a < tam_b):
        encaixa = False
    else:
        dif = tam_a - tam_b
        for idx in range(dif, tam_a):
            if (a[idx] != b[idx - dif]):
                encaixa = False
                break
                    
    if encaixa:
        print("encaixa")
    else:
        print("nao encaixa")