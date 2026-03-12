import random

def number_guesser():
    print("Welcome to the Number Guesser Game!")
    try:
        min_range = int(input("Enter the minimum number of the range: "))
        max_range = int(input("Enter the maximum number of the range: "))
        if min_range >= max_range:
            print("Minimum should be less than maximum. Please restart the game.")
            return
    except ValueError:
        print("Please enter valid integer values for the range.")
        return

    number_to_guess = random.randint(min_range, max_range)
    attempts = 0

    while True:
        try:
            guess = int(input(f"Guess a number between {min_range} and {max_range}: "))
            attempts += 1
            if guess < min_range or guess > max_range:
                print(f"Please enter a number within the range {min_range} to {max_range}.")
                continue
            if guess < number_to_guess:
                print("Too low!")
            elif guess > number_to_guess:
                print("Too high!")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid integer.")

if __name__ == '__main__':
    number_guesser()