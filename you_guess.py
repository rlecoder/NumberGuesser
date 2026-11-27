import random

while True:
    while True:
        difficulty = input("Choose a difficulty level (easy, medium, hard): ")
        difficulty = difficulty.lower()

        if difficulty == "easy":
            range_limit = (1, 25)
            break
        elif difficulty == "medium":
            range_limit = (1, 50)
            break
        elif difficulty == "hard":
            range_limit = (1, 100)
            break
        else:
            print("Invalid difficulty level.")

    number = random.randint(range_limit[0], range_limit[1])
    attempts = 0

    while True:
        try:
            guess = int(input(f"Pick a whole number between {range_limit[0]} and {range_limit[1]}: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess < range_limit[0] or guess > range_limit[1]:
            print(f"Please enter a number between {range_limit[0]} and {range_limit[1]}.")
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

    while True:

        play_again = input("Would you like to play again? (yes/no): ").lower()

        if play_again == "yes":
            print("Starting another round...")
            break
        elif play_again == "no":
            print("Thanks for playing!")
            break
        else:
            print("Invalid selection.")

    if play_again == "no":
        break 