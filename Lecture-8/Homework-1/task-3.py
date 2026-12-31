# Question 13: Locker checks
# A school checks its lockers, but some are out of use. Write a program that meets these
# requirements:
# 1. Ask for the number of lockers using the prompt Lockers: .
# 2. Ask for a number using the prompt Skip multiples of: . Assume it is 1 or more.
# 3. Loop through the lockers from 1 to the number of lockers.
# 4. Use continue to skip every locker number that is a multiple of the second number.
# 5. Output each locker that is checked in the form Check locker 1.
num_lockers = int(input("Lockers: "))
skip_multiples = int(input("Skip multiples of: "))

for locker in range(1, num_lockers + 1):
    if locker % skip_multiples == 0:
        continue
    print(f"Check locker {locker}")
    
