# Ticket price is set
TICKET_PRICE= 8

# getiing input from user
tickets = int(input("Number of tickets: "))

# function to calculate total price
def calculate_total_price(num_tickets, ticket_price):
    return num_tickets * ticket_price


total=calculate_total_price(tickets, TICKET_PRICE)
print(f"Total cost: ${total}")
total=calculate_total_price(5, 6)
print(f"Total cost: ${total}")
#print total price


