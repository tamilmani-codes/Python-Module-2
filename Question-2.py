def result(a, b):
    m = a % b
    print("Modulo of", a, "and", b, "is:", m)
    return m

x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))
result(x, y)