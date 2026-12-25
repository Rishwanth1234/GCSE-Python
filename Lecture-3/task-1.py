# Write a program which takes user age as input and prints if he/she is a adult or kid 

# sample input: 
# Enter your age: 15 

# sample output: 
# You're a Kid..

# sample input: 
# Enter your age: 23

# sample output: 
# You're a Adult..

age=int(input("what is your age?"  ))
if age >= 18:
    print("You're a Adult..")
else:
    print( "You're a Kid..")
