def sum_natural(n):
    if n <= 0:
        return 0
    return n + sum_natural(n - 1)

number = int(input("Enter n: "))
print("Sum:", sum_natural(number))
