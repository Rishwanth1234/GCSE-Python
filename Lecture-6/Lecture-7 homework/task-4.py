# Ask the user how many snacks they are buying
snacks = int(input("How many snacks: "))

# Create a variable to store the total cost
total = 0

# Repeat the loop for each snack
for x in range(snacks):

    # Ask for the price of the current snack
    price = int(input("Price: "))

    # Add the snack price to the running total
    total = total + price

# Display the total cost with a dollar sign
print("Total: $", total, sep="")

# Check whether the total is at least $20
if total >= 20:

    # Give a free drink if the total is $20 or more
    print("Free drink")

else:
    # Do not give a free drink if the total is below $20
    print("No free drink")