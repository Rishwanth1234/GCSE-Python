# Question 15: Element Battle

# Fire beats Grass, Water beats Fire, and Grass beats Water.

## Your program must:
# 1. Create constants FIRE = 1, WATER = 2 and GRASS = 3
# 2. Let the computer choose an element at random
# 3. Output the menu shown in the sample runs
# 4. Ask "Enter your choice: " and store an integer
# 5. For an invalid choice, output
#    "Invalid choice. Going with FIRE.." and use Fire
# 6. Output "Computer Choice: " followed by FIRE, WATER or GRASS
# 7. Output "Draw" when the choices match
# 8. Use and with or to output "You WIN" or "You LOSE
import random

FIRE = 1
WATER = 2
GRASS = 3

print("Choose your element:")
print("1. Fire")
print("2. Water")
print("3. Grass")

choice = int(input("Enter your choice: "))

if choice < 1 or choice > 3:
    print("Invalid choice. Going with FIRE..")
    choice = FIRE

computer = random.randint(1, 3)

if computer == FIRE:
    print("Computer Choice: FIRE")
elif computer == WATER:
    print("Computer Choice: WATER")
else:
    print("Computer Choice: GRASS")

if choice == computer:
    print("Draw")
elif (choice == FIRE and computer == GRASS) or \
     (choice == WATER and computer == FIRE) or \
     (choice == GRASS and computer == WATER):
    print("You WIN")
else:
    print("You LOSE")