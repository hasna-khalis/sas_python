def est_premier(n):
    if n < 2:
        return False
    i = 2
    while i < n:
        if n % i == 0:
            return False
        i = i + 1
    return True

def compter_premiers(limite):
    compteur = 0
    i = 2
    while i <= limite:
        if est_premier(i):
            compteur = compteur + 1
        i = i + 1
    return compteur

assert est_premier(97) == True
assert est_premier(91) == False
assert compter_premiers(100) == 25