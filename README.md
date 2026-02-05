# Guess Number Game

A beginner-friendly Python console game where the computer randomly selects a number between 1 and 100, and the player tries to guess it correctly with helpful feedback after each attempt.

---

## About the Project

This project is designed for Python beginners to practice core programming concepts such as:
- Loops
- Conditional statements
- User input handling
- Exception handling
- Random number generation

The game continues until the user guesses the correct number, making it simple, interactive, and easy to understand.

---

## How the Game Works

1. The program generates a random number between **1 and 100**
2. The user is prompted to enter a guess
3. Based on the input:
   - If the guess is higher than the number → **Too high**
   - If the guess is lower than the number → **Too low**
   - If the guess is correct → **Congratulations message**
4. If the input is not a number, the program asks the user to enter a valid number
5. The game runs until the correct number is guessed

---

## Features

- Random number generation
- Unlimited attempts
- Clear user feedback
- Handles invalid (non-numeric) input
- Simple and clean logic

---

## Tech Stack

- Python 3
- `random` module

---

## How to Run the Program

1. Make sure Python is installed on your system
2. Clone the repository or download the file
3. Run the program using the command:

```bash

## Output
python main.py

Guess the number between 1 and 100: 40
Too low!
Guess the number between 1 and 100: 70
Too high!
Guess the number between 1 and 100: 55

Congratulations! You guessed the number
