import random

def game():
    secret = random.randint(1, 10)
    score = 100
    print("Guess the number between 1 and 10.")

    while True:
        guess = int(input("Your guess: "))
        if guess == secret:
            print("Correct guess!")
            return score
        score -= 10
        print("Try again.")
        if score <= 0:
            print("Game over. The number was", secret)
            return 0

try:
    with open("hiscore.txt", "r", encoding="utf-8") as file:
        old_text = file.read().strip()
        old_score = int(old_text) if old_text else 0
except FileNotFoundError:
    old_score = 0

new_score = game()
print("Your score:", new_score)

if new_score > old_score:
    with open("hiscore.txt", "w", encoding="utf-8") as file:
        file.write(str(new_score))
    print("New high score saved!")
else:
    print("Previous high score remains:", old_score)
