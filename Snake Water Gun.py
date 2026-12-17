import random
choices = ["snake", "water", "gun"]
print("Welcome to Snake, Water, Gun!")
while True:
    user = input("Choose snake, water, or gun (or quit): ").lower().strip()

    if user == "quit":
        print("Thanks for playing!")
        break

    if user not in choices:
        print("Invalid choice. Try again.")
        continue

    computer = random.choice(choices)
    print("You:", user)
    print("Computer:", computer)

    if user == computer:
        print("It's a tie!")
    elif ((user == "snake" and computer == "water")
          or (user == "water" and computer == "gun")
          or (user == "gun" and computer == "snake")):
        print("You win!")
    else:
        print("Computer wins!")
