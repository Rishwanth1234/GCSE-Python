# 1) Write a program which can multiply all the numbers from 1 to n and print the product result 
# - take the n value from the user 
# explaination: 
# 1 2 3 4 5 
# product = 1 
# - 1 
# product = product * 1 = 1 * 1 = 1 
# product = 1 
# - 2 
# product = product * 2 = 1 * 2 = 2 
# product = 2 
# - 3 
# product = product * 3 = 2 * 3 = 6 
# product = 6 
# - 4 
# product = product * 4 = 6 * 4 = 24 
# product = 24 
# - 5 
# product = product * 5 = 24 * 5 
# product = 120 

# 2) Write a program which can add all the odd numbers starting from 1 to n and print the result
# hint: use step to generate odd numbers 

# 3) Write a program which can add all the even numbers starting from 1 to n and print the result 

n = int(input("Enter the value of n: "))
product = 1 
for num in range(1,n+1): 
  product *= num 

print(f"Product: {product}")

n = int(input("Enter the value of n: "))
total = 0
for num in range(1,n+1,2): 
    total += num 

print(f"total: {total}")

n = int(input("Enter the value of n: "))
total = 0
for num in range(0,n+1,2): 
    total += num 

print(f"total: {total}")