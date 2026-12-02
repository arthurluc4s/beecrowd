#Frequência de Números

n = int(input())

fequencia = [0] * 2001

for _ in range(n):
    x = int(input())
    fequencia[x] += 1

for num in range(len(fequencia)):
    if fequencia[num] > 0:
        print("{} aparece {} vez(es)". format(num, fequencia[num]))