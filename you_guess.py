import random

number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Pick a whole number between 1 and 100: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.")
        continue

    attempts += 1

    if guess > number:
        print("Too high")
    elif guess < number:
        print("Too low")
    else:
        print("Correct")
        break

print(f"You guessed the number in {attempts} attempts.")