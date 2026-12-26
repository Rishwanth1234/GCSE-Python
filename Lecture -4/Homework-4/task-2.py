# Question 12: Cinema Discount

# Your program must:
# 1. Ask "Enter age: " and store it as an integer
# 2. Treat ages under 12, or 60 and over, as discount ages
# 3. Use a single condition with a logical operator
# 4. Output "Discount ticket" or "Full price ticket"
age = int(input("Enter age: "))

if age < 12 or age >= 60:
    print("Discount ticket")
else:
    print("Full price ticket")