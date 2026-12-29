prix=float(input("le prix dans le compteur ? :"))
heur=int(input("l'heure de ce mement : "))
if prix<0 or heur<0 or heur >23 :
    print("erreur")
elif heur>=20 or heur<=5 :
    pyment=prix*1.5 
    print(f"le pyment est : {pyment:.2f}")
else:
    print(f"le pyment est : {prix:.2f}")