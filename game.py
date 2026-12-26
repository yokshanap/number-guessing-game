import random

play = "y"

while play == "y":
    secret = random.randint(1, 100)
    tries = 0
    guess = 0

    while tries < 7 and guess != secret:
        text = input("Enter a number from 1 to 100: ")

        if not text.isdigit():
            print("Please enter a number")
            continue

        guess = int(text)
        tries += 1

        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
        else:
            print("Correct! Tries:", tries)

    if guess != secret:
        print("Game over! The number was", secret)

    play = input("Play again? (y/n): ").lower()