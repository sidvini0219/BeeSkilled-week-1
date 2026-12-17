comment = input("Enter your comment: ").lower()

spam_words = ["make a lot of money", "buy now", "subscribe this", "click this"]

if any(word in comment for word in spam_words):
    print("This is a spam comment.")
else:
    print("This is not a spam comment.")
