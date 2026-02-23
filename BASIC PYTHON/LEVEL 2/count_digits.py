# Count digits in number
num = int(input("Enter a number: "))
count = 0
temp = num
while temp > 0:
    count = count + 1
    temp = temp // 10
print("Number of digits =", count)
