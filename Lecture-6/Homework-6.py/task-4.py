# Ask the user to enter the players' names
players = input("Players: ")

# Remove all spaces from the input
players = players.replace(" ", "")

# Split the names into a list using commas
players = players.split(",")

# Create an empty list to store formatted names
lineup = []

# Loop through each player in the list
for i in range(len(players)):

    # Capitalise the first letter of the player's name
    name = players[i].capitalize()

    # Display the player's number and name
    print("Player", i + 1, ":", name)

    # Add the formatted name to the line-up list
    lineup.append(name)

# Join the names using | as a separator
print("Line-up:", " | ".join(lineup))