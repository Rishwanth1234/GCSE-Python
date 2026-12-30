# Store the questions and their matching answers
questions = {
    "when does school start?": "School starts at 8:30.",
    "where is the library?": "The library is on floor 2."
}

# Use an infinite loop to keep asking for questions
while True:

    # Ask the user to enter a question
    question = input("Ask: ")

    # Remove extra spaces and convert to lowercase
    question = question.strip().lower()

    # Check whether the user entered an empty question
    if question == "":

        # Ask the user to enter a question
        print("Please type a question.")

    # Check whether the question matches a stored question
    elif question in questions:

        # Display the answer to the matching question
        print(questions[question])

    else:
        # Display this if the question is not recognised
        print("I do not know that yet.")