# Question 13: Game Login

# The username is rishi and the password is level4.

# Your program must:
# 1. Ask "Username: " and "Password: "
# 2. Output "Access granted" when both are correct
# 3. Output "Wrong password" when only the username is correct
# 4. Output "Unknown user" for any other username
# 5. Use an if, elif and else solution
username = input("Username: ")
password = input("Password: ")

if username == "rishi" and password == "level4":
    print("Access granted") 
elif username == "rishi" and password != "level4":
    print("Wrong password") 
else:
    print("Unknown user")
   