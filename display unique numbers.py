numbers = set()

for i in range(8):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.add(number)

print("Unique numbers:", numbers)
