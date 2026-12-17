file_name = "log.txt"
found = False

with open(file_name, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        if "python" in line.lower():
            print("Python found on line:", line_number)
            found = True

if not found:
    print("The word 'python' was not found.")
