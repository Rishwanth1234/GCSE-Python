sandwich = int(input("Sandwich price: "))
drink = int(input("Drink price: "))
dessert = int(input("Dessert price: "))
friends = int(input("Number of friends: "))

total = sandwich + drink + dessert
each = total // friends
left = total % friends

print(f"Total: ${total}")
print(f"Each pays: ${each}")
print(f"Left to pay: ${left}")
print("-" * 20)