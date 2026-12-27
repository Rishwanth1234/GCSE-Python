# Question 15: Secret club code
# A club turns a password word into a secret code. Write a program that:
# 1. asks for a word using the prompt Enter a word:
# 2. converts the word to lower case
# 3. starts with an empty string for the code
# 4. loops through every character of the word
# 5. uses match to replace a with 1, e with 2, i with 3, o with 4 and u with 5
# 6. keeps every other character as it is
# 7. outputs Code: followed by the code in upper case
# 8. outputs Backwards: followed by the reversed code in upper case

# Ask the user to enter a word and convert it to lower case
word = input("Enter a word: ").lower()

# Start with an empty string
code = ""

# Loop through every character
for char in word:
    match char:
        case "a":
            code += "1"
        case "e":
            code += "2"
        case "i":
            code += "3"
        case "o":
            code += "4"
        case "u":
            code += "5"
        case _:
            code += char

# Output the code in upper case
print("Code:", code.upper())

# Output the reversed code in upper case
print("Backwards:", code[::-1].upper())