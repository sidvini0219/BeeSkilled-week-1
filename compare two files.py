with open("file1.txt", "r", encoding="utf-8") as file:
    content1 = file.read()

with open("file2.txt", "r", encoding="utf-8") as file:
    content2 = file.read()

if content1 == content2:
    print("Both files have identical contents.")
else:
    print("The files have different contents.")
