# This program checks whether an input is a valid binary number and converts it into denary
binary = input("Binary: ")

valid = True

for digit in binary:
    if digit != "0" and digit != "1":
        valid = False

if valid and len(binary) > 0:
    decimal = int(binary, 2)
    print("Denary:", decimal)
else:
    print("Not a binary number")