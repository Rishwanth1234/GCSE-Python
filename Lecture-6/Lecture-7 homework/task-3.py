# Ask the user how many days they trained
days = int(input("Days: "))

# Create a variable to store the total number of laps
total = 0

# Repeat the loop once for each day
for day in range(1, days + 1):

    # Calculate the laps for the current day
    # Day 1 starts at 2 laps and increases by 3 each day
    laps = 2 + (day - 1) * 3

    # Add the current day's laps to the running total
    total = total + laps

    # Display the day and the number of laps
    print("Day", day, ":", laps, "laps")

# Display the total number of laps completed
print("Total laps:", total)