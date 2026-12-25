sweets = int(input("Number of sweets: "))
friends = int(input("Number of friends: "))
each = sweets // friends
left = sweets % friends
print(f"Each friend gets: {each}")
print(f"Sweets left over: {left}")