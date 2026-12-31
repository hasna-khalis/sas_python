def calculation(a, b):
    return a+b , a-b 
somme, difference = calculation(12, 5)
print(somme)
print(difference)
assert calculation(12,5)== (17,7)
assert calculation(5,12)== (17,-7)
