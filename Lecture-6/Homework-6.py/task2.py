# Ask the user to enter a username
username = input("Choose a username: ")

# Remove spaces from the start and end
username = username.strip()

# Check if the username contains only letters and numbers
if username.isalnum():
    # Display the accepted username in lowercase
    print("Username accepted:", username.lower())
else:
    # Display an error message if invalid characters are found
    print("Username rejected: letters and numbers only")

