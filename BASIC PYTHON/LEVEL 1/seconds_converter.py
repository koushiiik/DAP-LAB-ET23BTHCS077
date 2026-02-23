# Convert seconds into hours/minutes/seconds
sec = int(input("Enter seconds: "))

h = sec // 3600
m = (sec % 3600) // 60
s = sec % 60

print(h, "hours", m, "minutes", s, "seconds")
