import random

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

attempt_count = 1
    
while True:
    if attempt_count % 2 == 1:
        computer_guess = (maximum_number + minimum_number) // 2
    else:
        computer_guess = random.randint(minimum_number, maximum_number)
    
    print(f"Your number is {computer_guess}")

    player_feedback = input("Is my guess high, low, or correct? ").lower()
     
    if player_feedback == "low":
         minimum_number = computer_guess + 1
         attempt_count += 1
         print("guessing again...")
    elif player_feedback == "high":
        maximum_number = computer_guess - 1
        attempt_count += 1
        print("guessing again...")
    elif player_feedback == "correct":
        print(f"I guessed the number in {attempt_count} attempts.")
        break
    else:
        print("Invalid selection.")

