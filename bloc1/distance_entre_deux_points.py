
import math
x1=float(input("Donner la valeure de le point x1: "))
y1=float(input("Donner la valeure de le point y1: "))
x2=float(input("Donner la valeure de le point x2: "))
y2=float(input("Donner la valeure de le point y2: "))

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"Distance : {distance:.2f}")