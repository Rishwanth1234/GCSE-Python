# Write a program which takes the playing hours of a kid 
# and based on that you should print the following 

# 0-2: Good 
# 2-4: You need to decrease the game time 
# >4: Bad 
# negative number: Invalid hours 

# sample input: 
# Enter your game hours: 33

# sample output: 
# # Bad 

game_hours=int(input("How long do you spend playing games:(hours)" ))
if game_hours < 2  and game_hours > 0:
    print("Good")
elif game_hours <= 4:
    print("You need to decrease the game time")
elif game_hours > 4:
    print("Bad")
else:
    print("Invalid hours ")


