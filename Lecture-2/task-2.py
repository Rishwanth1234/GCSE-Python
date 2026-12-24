# Age Calculator: 
# Write a program which takes two values from the user 
# first one is birth year next current year 
# using birth year and current year you will calculate the age of the person 

# sample input: 
# Enter Birth year: 2006 
# Enter current year: 2026 

# sample output: 
# You're 20 years old...

brith_year=int(input("Insert birth year : "))
current_year=int(input("Insert current year : "))
age=(current_year-brith_year)
print(f"You're {age} years old")

