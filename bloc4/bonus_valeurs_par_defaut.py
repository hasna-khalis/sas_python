def calcul_total(prix, remise=0, frais=5):
    return prix - prix * remise / 100 + frais

assert calcul_total(100) == 105.0
assert calcul_total(100, 10) == 95.0
assert calcul_total(200, frais=0) == 200.0