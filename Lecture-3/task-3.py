# Write a program for toss application 
# take a input from user and check if it is matching with the toss or not if yes print Win message else print loose message 

# sample input: 
# 1. Heads 
# 2. Tails 
# Choose one: 1 

# sample output: 
# spinning...
# Tails 
# You loose 

# # sample input: 
# # 1. Heads 
# # 2. Tails 
# # choose one: 2 

# # sample output: 
# # spinning...
# # Tails 
# # You won 

# # sample input: 
# # 1. Heads 
# # 2. Tails 
# # choose one: 4 

# # sample output: 
# # Invalid choice. Try again 

import random
import time
heads = 1
tails = 2
result=int(input("Choose either Heads(1) or Tails(2)"))
if result > 2 or result <= 0:
    print ("Invalid output")
else:
    output = random.randint(1,2)
    print("spinning...")
    time.sleep(3)
    print(output)
    if result == output:
        print("You won")
    else:
        print ("You loose")
