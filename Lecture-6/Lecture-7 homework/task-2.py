# Ask the user to enter a number as an integer
number = int(input("Number: "))

# Loop through the numbers 1 to 10
for x in range(1, 11):

    # Multiply the number by the current value of x
    answer = number * x

    # Display the multiplication and its answer
    print(number, "x", x, "=", answer)