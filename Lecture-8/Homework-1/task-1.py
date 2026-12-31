# Question 11: Rocket countdown
# A science museum wants a countdown for its model rocket. Write a program that meets these
# requirements:
# 1. Ask for the starting number using the prompt Start: and store it as an integer.
# 2. Use a while loop to output each number from the start down to 1, one per line.
# 3. After the loop, output Lift off!
start_number =int(input("Enter a starting integer:"))
count = start_number
while count > 0:
    print(count)
    count -= 1
print("Lift off !")