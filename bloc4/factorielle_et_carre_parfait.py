def factorielle(n):
    resultat = 1
    i = 1
    while i <= n:
        resultat = resultat * i
        i = i + 1
    return resultat
print(factorielle(5))

def est_carre_parfait(nombre):
    i = 0
    while i * i < nombre:
        i = i + 1
    return i * i == nombre

assert est_carre_parfait(49) == True
assert est_carre_parfait(50) == False

