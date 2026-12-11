
import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

attempts = 0

print("WELCOME TO THE GUESS THE NUMBER GAME!")
print("I have selected a number between 1 and 100.")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > secret_number:
        print("Too high! Try again.")

    elif guess < secret_number:
        print("Too low! Try again.")

    else:
        print("Congratulations! You guessed the correct number.")
        print("Number of attempts:", attempts)
        break
