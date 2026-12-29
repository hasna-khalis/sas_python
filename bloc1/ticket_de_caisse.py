article =input(" donnes le nom d'article")
prix = float(input("le prix est"))
quantite =int(input ("le quantiter"))

totale = prix*quantite 
remise = (totale*10)/100
payer = totale - remise

print(f"le article")
print(f"le totale {totale:.2f}dh")
print(f"remisen 10 %{remise:.2f}")
print(f"Le montant à payer : {payer:.2f} dh")