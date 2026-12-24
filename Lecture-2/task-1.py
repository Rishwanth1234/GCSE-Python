# Write a program which takes Three friends individual bill amount 
# and it will print the total amount of the bill 
# , average bill of each person 


# sample input: 
# Friend-1 Bill: 100 
# Friend-2 Bill: 50 
# Friend-3 Bill: 150 

# sample output: 
# Total Bill Amount: $ 300
# Average Bill Amount: $ 100 

friend_1=int(input("Friend-1 Bill:",   ))
friend_2=int(input("Friend-2 Bill:",   ))
friend_3=int(input("Friend-3 Bill:",   ))
total=friend_1 + friend_2 + friend_3
print(f"Total Bill amount : ${total}")
print(f"Average Bill amount : ${total/3}")

