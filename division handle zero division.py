a = int(input("Enter a: "))
b = int(input("Enter b: "))

try:
    print("Result:", a / b)
except ZeroDivisionError:
    print("Infinite")
