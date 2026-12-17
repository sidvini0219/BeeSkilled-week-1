numbers = []

for i in range(4):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number)

total = sum(numbers)

print("List:", numbers)
print("Sum:", total)
