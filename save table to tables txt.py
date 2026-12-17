number = int(input("Enter a number: "))
table = [number * i for i in range(1, 11)]

with open("Tables.txt", "w", encoding="utf-8") as file:
    for value in table:
        file.write(str(value) + "\n")

print("Table saved in Tables.txt")
