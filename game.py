import random

secret = random.randint(1, 100)
tries = 0

print("Guess a number from 1 to 100")

while True:
    text = input("Your guess: ")

    if not text.isdigit():
        print("Please type a number")
        continue

    guess = int(text)
    tries += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print("Correct! Tries:", tries)
        break