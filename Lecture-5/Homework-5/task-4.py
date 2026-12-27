# A word game gives a point for a word that reads the same both ways. Write a program that:
# 1. asks for a word using the prompt Enter a word:
# 2. converts the word to lower case
# 3. uses slicing to make the reversed word
# 4. outputs Reversed: followed by the reversed word
# 5. uses a short-hand if-else to store Mirror word if both are the same, otherwise Not a
# mirror word
# 6. outputs the stored result

# Ask the user to enter a word and convert it to lower case
word = input("Enter a word: ").lower()

# Reverse the word using slicing
reversed_word = word[::-1]

# Output the reversed word
print("Reversed:", reversed_word)

# Use a short-hand if-else statement
result = "Mirror word" if word == reversed_word else "Not a mirror word"

# Output the result
print(result)