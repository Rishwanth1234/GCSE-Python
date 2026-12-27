# Ask the user for their quiz score
score = int(input("Score: "))

# Check if the score is outside the valid range
if score < 0 or score > 50:
    print("Invalid score")

# Award a gold medal for scores of 40 or more
elif score >= 40:
    print("Gold medal")

# Award a silver medal for scores of 25 or more
elif score >= 25:
    print("Silver medal")

# Display a message for scores below 25
else:
    print("Keep practising")
