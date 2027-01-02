# This program converts denary numbers into binary and binary numbers into denary
number = int(input("Number: "))

binary = bin(number)[2:]
print("Binary:", binary)

binary_number = input("Binary number: ")
decimal = int(binary_number, 2)

print("Denary:", decimal)