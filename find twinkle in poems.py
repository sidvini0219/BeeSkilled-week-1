with open("poems.txt", "r", encoding="utf-8") as file:
    content = file.read()

if "twinkle" in content.lower():
    print("The word 'twinkle' is present.")
else:
    print("The word 'twinkle' is not present.")
