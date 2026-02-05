import random

answer = random.randint(1, 100)

while True:
    user_guess = input("Guess the number between 1 and 100: ")

    try:
        user_guess = int(user_guess)
    except ValueError:
        print("Please enter a valid number")
        continue

    if user_guess > answer:
        print("Too high!")
    elif user_guess < answer:
        print("Too low!")
    else:
        print("\nCongratulations! You guessed the number")
        break
