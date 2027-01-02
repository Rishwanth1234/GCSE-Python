# Question 15: Treasure chest code
# A game hides treasure in a chest that opens with a secret number. The player has 5 attempts.
# Write a program that meets these requirements:
# 1. Store the secret number 37 in a constant called SECRET.
# 2. Keep asking with the prompt Code: while the player has used fewer than 5 attempts.
# 3. If the number is below 1 or above 50, output Out of range and use continue, so that it does not count as an attempt.
# 4. Otherwise count it as an attempt.
# 5. If the number is correct, output Chest opened in followed by the number of attempts and the word attempts, then use break.
# 6. If the number is too low, output Higher. If it is too high, output Lower.
# 7. If all 5 attempts are used without success, output Chest locked. Use else with the while loop.
SECRET = 37
num_attempt = 5

while num_attempt > 0:
    code_guess = int(input("Code: "))

    if code_guess < 1 or code_guess > 50:
        print("Out of range")
        continue

    num_attempt -= 1

    if code_guess == SECRET:
        print(f"Chest opened in {5 - num_attempt} attempts")
        break
    elif code_guess < SECRET:
        print("Higher")
    else:
        print("Lower")

else:
    print("Chest locked")
   

