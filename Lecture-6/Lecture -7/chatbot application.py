QUESTION1 = "what is your name?"
ANSWER1 = "My name is Rishwanth"

QUESTION2 = "what is your favourite colour?"
ANSWER2 = "My favourite colour is blue"

QUESTION3 = "What is your current age?"
ANSWER3 = "My current age is 15"

QUESTION4 = "What is your favourite animal?"
ANSWER4 = " My favourite animal is a tiger"

QUESTION5 ="Where do you live?"
ANSWER5 ="I live in Rugby,Uk"
while True :
    prompt = input("Ask a question about myself: ")

    if prompt.lower().replace(" ","") in QUESTION1.lower().replace(" ","") :
        print (f"Answer:{ANSWER1}")
    elif prompt.lower().replace(" ","") in QUESTION2.lower().replace(" ","") :
        print (f"Answer:{ANSWER2}")
    elif prompt.lower().replace(" ","") in QUESTION3.lower().replace(" ","") :
        print (f"Answer:{ANSWER3}")
    elif prompt.lower().replace(" ","") in QUESTION4.lower().replace(" ","") :
        print (f"Answer:{ANSWER4}")
    elif prompt.lower().replace(" ","") in QUESTION5 .lower().replace(" ",""):
        print (f"Answer:{ANSWER5}")
    else:
        print("Sorry I cannot answer that question")