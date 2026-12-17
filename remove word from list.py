def remove_word(words, word):
    result = []
    for item in words:
        item = item.strip()
        if item != word:
            result.append(item)
    return result

words = ["Harry", " Sohan ", "Sachin", " Rahul "]
word = input("Enter the word to remove: ")

print("Updated list:", remove_word(words, word))
