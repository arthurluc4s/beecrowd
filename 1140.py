#Flores Florescem da França

while True:

    frase = input().strip()

    if (frase == "*"):
        break

    palavras = frase.upper().split()

    letra_inicial = palavras[0][0]

    eh_tautograma = True
    for p in palavras:
        primeira_letra = p[0]
        if(primeira_letra != letra_inicial):
            eh_tautograma = False
            break
    
    if eh_tautograma:
        print("Y")
    else:
        print("N")