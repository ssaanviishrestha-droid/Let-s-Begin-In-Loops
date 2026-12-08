num = int(input("Enter a number: "))
n = int(input("Enter how many powers: "))

for i in range(1, n + 1):
    power = num ** i
    print(num, "^", i, "=", power)