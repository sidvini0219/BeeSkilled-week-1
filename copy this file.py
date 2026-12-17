with open("this.txt", "r", encoding="utf-8") as source:
    content = source.read()

with open("this_copy.txt", "w", encoding="utf-8") as destination:
    destination.write(content)

print("File copied to this_copy.txt.")
