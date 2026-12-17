dictionary = {
    "pankha": "fan",
    "dabba": "box",
    "vastu": "item"
}

word = input("Enter a Hindi word to find its meaning: ").strip()

if word in dictionary:
    print("Meaning:", dictionary[word])
else:
    print("Word not found in the dictionary.")
