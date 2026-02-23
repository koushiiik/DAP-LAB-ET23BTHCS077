# Find largest digit in number
num = int(input("Enter a number: "))
largest = 0
temp = num
while temp > 0:
    digit = temp % 10
    if digit > largest:
        largest = digit
    temp = temp // 10
print("Largest digit in", num, "=", largest)
