# This program converts a locker number into binary, counts the 1s and checks if it is a palindrome
number = int(input("Locker number: "))

binary = bin(number)[2:]

print("Code:", binary)

ones = 0

for digit in binary:
    if digit == "1":
        ones += 1

print("Ones:", ones)

if binary == binary[::-1]:
    print("Mirror code")
else:
    print("Normal code")