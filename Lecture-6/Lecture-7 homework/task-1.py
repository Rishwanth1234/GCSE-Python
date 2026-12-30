# Ask the user to enter a book title
title = input("Title: ")

# Ask the user to enter a word to search for
word = input("Word: ")

# Convert both strings to lowercase to ignore capitals
title = title.lower()
word = word.lower()

# Check whether the word appears in the title
if word in title:
    print("Found")
else:
    # Display this if the word is not in the title
    print("Not found")