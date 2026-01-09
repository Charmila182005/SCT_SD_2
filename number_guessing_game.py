# Task 2: Number Guessing Game
# Software Development Internship - SkillCraft Technology
# Author: Charmila Reddy L

import random

print("=== Number Guessing Game ===")

# Generate random number between 1 and 10
random_number = random.randint(1, 10)

try:
    guess = int(input("Guess a number between 1 and 10: "))

    if guess == random_number:
        print("🎉 Congratulations! You guessed correctly.")
    else:
        print("❌ Wrong guess.")
        print("The correct number was:", random_number)

except ValueError:
    print("❌ Please enter a valid number.")