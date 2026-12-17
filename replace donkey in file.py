file_name = "donkey.txt"

with open(file_name, "r", encoding="utf-8") as file:
    content = file.read()

content = content.replace("Donkey", "######")

with open(file_name, "w", encoding="utf-8") as file:
    file.write(content)

print("Updated file successfully.")
