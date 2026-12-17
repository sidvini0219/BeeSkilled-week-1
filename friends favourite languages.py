favourite_languages = {}

for i in range(4):
    name = input(f"Enter friend {i + 1}'s name: ")
    language = input(f"Enter {name}'s favourite language: ")
    favourite_languages[name] = language

print("Friends and their favourite languages:")
print(favourite_languages)
