# Find area of circle/rectangle/triangle
import math

print("1. Circle")
print("2. Rectangle")
print("3. Triangle")
ch = int(input("Enter choice: "))

if ch == 1:
    r = float(input("Enter radius: "))
    area = math.pi * r * r
    print("Area of circle =", round(area, 2))
elif ch == 2:
    l = float(input("Enter length: "))
    b = float(input("Enter breadth: "))
    area = l * b
    print("Area of rectangle =", area)
elif ch == 3:
    base = float(input("Enter base: "))
    h = float(input("Enter height: "))
    area = 0.5 * base * h
    print("Area of triangle =", area)
else:
    print("Wrong choice!")
