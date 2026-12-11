from math import factorial

n = int(input("Enter the number of rows: "))

for i in range(n):
    print(" " * (n - i - 1), end="")
    for j in range(i + 1):
        c = factorial(i) // (factorial(j) * factorial(i - j))
        print(c, end=" ")
    print()