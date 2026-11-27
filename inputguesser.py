print("""Welcome to InputGuesser!
    Choose a minimum number and a maximum number.
    Then think of a number within that range.
    I will try to guess it!""")

while True:
    try:
        minimum_number = int(input("What is your minimum number? "))
        maximum_number = int(input("What is your maximum number? "))
    except ValueError:
            print("Please enter a whole number.")
            continue

    if minimum_number > maximum_number:
        print("minimum number cannot be greater than maximum number.")
    else:
        break


computer_guess = (maximum_number + minimum_number) // 2
print(f"Your number is {computer_guess}")

player_feedback = input("Is my guess high, low, or correct? ").lower()