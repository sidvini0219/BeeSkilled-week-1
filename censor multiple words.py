file_name = "donkey.txt"
words = ["Donkey", "badword", "stupid"]  # Add the words you want to censor.

with open(file_name, "r", encoding="utf-8") as file:
    content = file.read()

for word in words:
    content = content.replace(word, "#" * len(word))

with open(file_name, "w", encoding="utf-8") as file:
    file.write(content)

print("Censored words and updated the file.")
