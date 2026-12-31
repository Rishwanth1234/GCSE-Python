# 1) Write a program which takes two values as input start and stop and prints all the even numbers from start to stop 

# sample input: 
# start: 1 
# stop: 10 

# sample output: 
# 2 4 6 8 10 


# 2) Write a program which takes two values as input start and stop and prints all the odd numbers from start to stop 

# sample input: 
# start: 2 
# stop: 10 

# sample output: 
# 3 5 7 9 

# - do it using while

start_value=int(input("Enter start value:"))
stop_value=int(input("Enter stop value:"))
number = start_value
while number <= stop_value :
    if number % 2 == 0:
        print(number)
    number += 1

start_value=int(input("Enter start value:"))
stop_value=int(input("Enter stop value:"))
number = start_value
while number <= stop_value :
    if number % 2 != 0:
        print(number)
    number += 1



    
