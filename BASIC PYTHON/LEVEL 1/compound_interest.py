# Calculate compound interest
p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time in years: "))
n = int(input("Enter compounding frequency: "))

amt = p * (1 + r/(100*n)) ** (n*t)
ci = amt - p

print("Compound Interest =", round(ci, 2))
print("Total Amount =", round(amt, 2))
