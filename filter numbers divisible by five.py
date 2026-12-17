numbers = [12, 15, 20, 23, 30, 41, 45, 50]
result = list(filter(lambda number: number % 5 == 0, numbers))
print("Numbers divisible by 5:", result)
