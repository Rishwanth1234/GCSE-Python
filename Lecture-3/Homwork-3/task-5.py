
# Import modules for random numbers and delays
import random
import time

# Ask the player for their name
name = input("Name: ")

# Ask the player for their starting points
points = int(input("Points: "))

# Display the rolling message
print("Rolling...")

# Pause the program for 2 seconds
time.sleep(2)

# Generate a random number between 1 and 6
roll = random.randint(1, 6)

# Display the dice result
print("You rolled", roll)

# Double the points if the player rolls a 6
if roll == 6:
    points *= 2

# Add 10 points if the player rolls a 4 or 5
elif roll == 4 or roll == 5:
    points += 10

# Add 2 points if the player rolls a 2 or 3
elif roll == 2 or roll == 3:
    points += 2

# Subtract 5 points if the player rolls a 1
else:
    points -= 5

# Display the player's updated points
print(name, "now has", points, "points")

# Check whether the player has won
if points >= 50:
    print("You win!")
else:
    print("Play again")
