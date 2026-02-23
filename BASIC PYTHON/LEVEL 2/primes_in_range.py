# Print all primes in range
start = int(input("Enter start: "))
end = int(input("Enter end: "))

print("Prime numbers between", start, "and", end, ":")
for num in range(start, end+1):
    if num > 1:
        flag = 0
        for i in range(2, num):
            if num % i == 0:
                flag = 1
                break
        if flag == 0:
            print(num, end=" ")
