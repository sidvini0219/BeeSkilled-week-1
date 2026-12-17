def print_pattern(n):
    for i in range(n, 0, -1):
        print("* " * i)

rows = int(input("Enter number of rows: "))
print_pattern(rows)
