# Write a program which can convert month number to month name 
# user will enter a number between 1 to 12 
# based on the number you should print relative month name 
# ex: 
# 1. January 
# 2. Febraury 
# 3. March 
# ... 
# 12. December 


# sample input: 
# Month number: 12 

# sample output: 
# Month: December 


# sample input: 
# Month number: 13 

# sample output: 
# Invalid month number..
# Month: None 

month_number =int(input("Enter month number:"))
month = None
match month_number :
    case 1 :
        month ="January"
    case 2:
        month ="February"
    case 3:
        month ="March"
    case 4:
        month ="April"
    case 5:
        month = "May"
    case 6:
        month ="June"
    case 7:
        month ="July"
    case 8:
        month ="August"
    case 9:
        month ="September"
    case 10:
        month ="October"
    case 11:
        month ="November"
    case 12:
        month ="December"
    case _ : 
        print("Invalid month")

print(f" Month: {month}")

    
