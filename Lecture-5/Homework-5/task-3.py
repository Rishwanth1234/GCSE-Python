# A canteen machine sells food by number. Write a program that:
# 1. asks for a choice using the prompt Enter choice: and converts it to an integer
# 2. uses match so that 1 stores Samosa, 2 stores Sandwich and 3 stores Juice
# 3. uses case _ to store Not available for any other number
# 4. stores the result in a variable called item
# 5. outputs You chose: followed by the item
# Complete the program:
# choice = int(input("Enter choice: "))
# match choice:
# case 1:
# item = "Samosa"
# Sample run 1
# Enter choice: 2
# You chose: Sandwich
# Sample run 2
# Enter choice: 8
# You chose: Not available

# Ask the user to enter their choice
choice = int(input("Enter choice: "))

# Use match-case to select the item
match choice:
    case 1:
        item = "Samosa"
    case 2:
        item = "Sandwich"
    case 3:
        item = "Juice"
    case _:
        item = "Not available"

# Output the chosen item
print("You chose:", item)