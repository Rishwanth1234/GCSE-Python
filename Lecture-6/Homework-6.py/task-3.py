# Ask the user to enter the notice
notice = input("Notice: ")

# Ask for the dish to find
dish = input("Find: ")

# Ask for the replacement dish
new_dish = input("Replace with: ")

# Find the position of the dish in the notice
index = notice.find(dish)

# Check if the dish was found
if index != -1:
    # Display the index where the dish was found
    print("Found at index:", index)
    # Replace the original dish with the new dish
    notice = notice.replace(dish, new_dish)
 
    # Display the updated notice
    print("New notice:", notice)
else:
    # Display a message if the dish was not found
    print("Dish not found")
