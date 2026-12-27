# Library name tag
# A library prints a tag from a member's first name.Write a program that:
#     1.asks for the name using the prompt Enter your name:
#     2.outputs Frist letter : followed by the first character
#     3.ouputs Last letter : followed by the last character
# Ask the user to enter their name
name = input("Enter your name: ")

# Output the first letter
print("First letter:", name[0])

# Output the last letter
print("Last letter:", name[len(name)-1])