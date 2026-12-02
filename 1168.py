#LED

def qtd_leds(n):
    if (n == '0' or n == '6' or n == '9'):
        return 6
    if (n == '1'):
        return 2
    if (n == '2' or n == '3' or n == '5'):
        return 5
    if (n == '4'):
        return 4
    if (n == '7'):
        return 3
    if (n == '8'):
        return 7

def soma_leds(numero):
    soma = 0
    for n in numero:
        soma += qtd_leds(n)

    return soma

n = int(input())

for _ in range(n):
    num = input().strip()

    print("{} leds".format(soma_leds(num)))