# 1.ask Enter height in cm : and Enter age : ,storing both as integers
# 2.use a condition that checks for a height of atleast 120 and an age of at least 10
# 3.output: You can ride or you cannot ride
# sample output:allowed
# Enter height in cm: 130
# You can ride.
# sample output:refused
# You cannot ride.

#input height from user
height = int(input("Enter height in cm:"))
#input age from user
age = int(input("Enter age:" ))
#height atleast 120 and an age of at least 10 required for a ride
if height < 120 or age < 10:
     print ("You cannot ride")
else :
     print ("You can ride")


