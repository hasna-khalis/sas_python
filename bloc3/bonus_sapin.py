haut=int(input("Hauteur est : "))
espaces = haut - 1
etoile = 1
i = 1

while i <= haut:
    print(" " * espaces + "*" * etoile)
    espaces = espaces - 1
    etoile = etoile + 2
    i = i + 1