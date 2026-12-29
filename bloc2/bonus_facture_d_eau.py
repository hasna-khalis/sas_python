volume = float(input("saisir le volume en m³ : "))

if volume < 0:
    print("erreur")
elif volume <= 6:
    prix = volume * 2
    print(f"le prix à payer : {prix:.2f} DH")
elif volume <= 20:
    reste = volume - 6
    prix = 12 + reste * 5
    print(f"le prix à payer : {prix:.2f} DH")
else:
    reste = volume - 20
    prix = 82 + reste * 8
    print(f"le prix à payer : {prix:.2f} DH")