secret = 37
essais = 0
n = 0

while n != secret:
    n = int(input("Ton nombre : "))
    essais = essais + 1

    if n > secret:
        print("Trop grand")
    elif n < secret:
        print("Trop petit")
    else:
        print("Bravo, trouvé en", essais, "essais")