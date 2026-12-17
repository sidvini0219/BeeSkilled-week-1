import random
secret_number = random.randint(1, 100)
guesses = 0
print("Guess the number between 1 and 100.")
while True:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid whole number.")
        continue

    guesses += 1

    if guess < 1 or guess > 100:
        print("Enter a number between 1 and 100.")
    elif guess < secret_number:
        print("Higher number please.")
    elif guess > secret_number:
        print("Lower number please.")
    else:
        print("Correct! You guessed the number.")
        print("Number of guesses:", guesses)
        break
