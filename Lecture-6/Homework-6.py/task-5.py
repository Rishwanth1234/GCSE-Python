# Ask the user to enter the robot commands
commands = input("Commands: ")

# Remove spaces at the start and end and convert to lowercase
commands = commands.strip().lower()

# Split the sentence into individual commands
commands = commands.split(" ")

# Create an empty string to store the robot's path
path = ""

# Initialise counters for valid and invalid commands
valid = 0
invalid = 0

# Loop through each command
for command in commands:

    # Check which command has been entered
    match command:

        case "up":
            # Add U to the path and increase the valid counter
            path += "U"
            valid += 1

        case "down":
            # Add D to the path and increase the valid counter
            path += "D"
            valid += 1

        case "left":
            # Add L to the path and increase the valid counter
            path += "L"
            valid += 1

        case "right":
            # Add R to the path and increase the valid counter
            path += "R"
            valid += 1

        case _:
            # Display the unknown command
            print("Unknown command:", command)

            # Increase the invalid counter
            invalid += 1

# Display the completed path
print("Path:", path)

# Display the total number of valid commands
print("Valid commands:", valid)

# Check whether any invalid commands were entered
if invalid == 0:
    # Display a success message if all commands were valid
    print("All commands understood")
else:
    # Display the number of invalid commands
    print("Ignored:", invalid)