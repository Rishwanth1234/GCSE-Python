# A cinema gives a wristband colour based on age.Write a program that:
#     1.asks for the age using the prompt Enter age:
#     2.converts tha age to an integer
#     3.uses a short-hand if-else statement to store greem if the age is 15 or more,otherwise yellow
# 4.outputs Wristband : followed by the colour

# Sample run 1
# Enter age: 15
# Wristband: green
# Sample run 2
# Enter age: 12
# Wristband: yellow
# Ask the user to enter their age
age = int(input("Enter age : "))

# Use a short-hand if-else statement
colour = "green" if age >= 15 else "yellow"

# Output the wristband colour
print("Wristband:", colour)