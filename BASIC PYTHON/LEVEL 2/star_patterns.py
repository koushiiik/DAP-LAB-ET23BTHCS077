# Print star patterns (* pyramid, triangle)
n = int(input("Enter number of rows: "))

# pyramid pattern
print("Pyramid pattern:")
for i in range(1, n+1):
    print(" " * (n-i) + "* " * i)

print()

# right triangle pattern
print("Triangle pattern:")
for i in range(1, n+1):
    print("* " * i)
