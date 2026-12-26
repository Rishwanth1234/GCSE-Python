# Question 14: Guess the Die

# Your program must:
# 1. Store 1 and 6 in the constants LOW and HIGH
# 2. Ask "Guess the die (1-6): " and store an integer
# 3. Use not to reject guesses outside the range
# 4. Do not roll the die if the guess is invalid
# 5. Otherwise, roll using the random module
# 6. Output "The die shows" followed by the number
# 7. Output "You win" if the guess matches, otherwise "Try again"
import random

LOW = 1
HIGH = 6

guess = int(input("Guess the die (1-6): "))

if guess < LOW or guess > HIGH:
    print("Invalid guess")
else:
    die = random.randint(LOW, HIGH)
    print("The die shows", die)

    if guess == die:
        print("You win")
    else:
        print("Try again")