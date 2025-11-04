import random

print("Welcome to the Number Guessing Game!")
print("I am thinking a number between 1 to 100")


def easy_level(num):
    # do this
    attempts = 10
    print(f"You have {attempts} attempts remaining to guess the number")
    while attempts > 0:
        # do this
        user_guess = int(input("Guess a number: "))
        if user_guess == num:
            return print(f"You got it! The answer is {num}")

        elif user_guess > num:
            print("Too high!")
        elif user_guess < num:
            print("Too low!")
        attempts -= 1
    print(f"You lost! The number was {num} ")


def hard_level(hard_num):
    # do this
    attempts = 5
    print(f"You have {attempts} attempts remaining to guess the number")
    while attempts > 0:
        # do this
        user_input = int(input("Guess a number: "))
        if user_input == hard_num:
            print(f"You got it! The answer is {hard_num}")
        elif user_input > hard_num:
            print("Too high!")
        elif user_input < hard_num:
            print("Too low!")

        attempts -= 1
    print(f"You lost!The number was {hard_num}")


level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()  # change into lowercase
Guess_num = random.choice(range(0, 101))  # since 101 is exclusive
# Guess_word is Global_scope, any code from anywhere can access this
# inside the local_scope= use "Global global_variable " but this mostly people avoid, so to not to modify the global variable values
# otherwise use the arguments inside the parameters, so the each function can able to use the global_variable containing value


if level == "easy":
    easy_level(Guess_num)  # calling the function out
elif level == "hard":
    hard_level(Guess_num)