# Find largest of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is largest")
elif b > a:
    print(b, "is largest")
else:
    print("Both are equal")
