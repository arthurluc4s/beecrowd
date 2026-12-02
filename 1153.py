#Fatorial Simples
n = int(input())

fat = 1

for x in range(1, n + 1):
    fat *= x

print(fat)

