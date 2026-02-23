# Find GCD and LCM
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# finding GCD
x = a
y = b
while y != 0:
    temp = y
    y = x % y
    x = temp
gcd = x

# finding LCM
lcm = (a * b) // gcd

print("GCD =", gcd)
print("LCM =", lcm)
