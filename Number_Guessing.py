import random


def number_guessing_game():

    secret_number = random.randint(1, 100)
    attempts = 0
    guess = None

    print("I'm thinking of a number between 1 and 100.")


    while guess != secret_number:

        try:
            guess = int(input("Enter your guess: "))
            attempts += 1


            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"Congratulations! You guessed it.")
        except ValueError:
            print("Please enter a valid whole number.")


    print(f"Total attempts: {attempts}")


if __name__ == "__main__":
    number_guessing_game()
