import random

while True:
    secret = random.randint(1, 100)
    tries = 10
    guessed = set()

    while tries > 0:
        guess = int(input("Enter number (1-100): "))

        if guess < 1 or guess > 100:
            print("Number out of range.")
            continue

        if guess in guessed:
            print("You entered this number before.")
            continue

        guessed.add(guess)
        tries -= 1

        if guess == secret:
            print("Congratulations!")
            secret = random.randint(1, 100)
            guessed.clear()
            continue

        if guess < secret:
            print("Too small.")
        else:
            print("Too big.")

        print("Remaining tries:", tries)

    answer = input("Play again? (y/n): ")

    if answer.lower() != "y":
        break