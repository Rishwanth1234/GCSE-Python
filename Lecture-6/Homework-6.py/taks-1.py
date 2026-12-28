# Ask the user to enter their name
name = input("Enter your name: ")

# Remove spaces from the start and end
name = name.strip()

# Capitalise the first letter of each word
name = name.title()

# Display the formatted name
print("Card for:", name)