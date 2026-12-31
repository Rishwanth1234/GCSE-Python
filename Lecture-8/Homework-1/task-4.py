# Question 14: Ticket number check
# A cinema studies the digits printed on each ticket. Write a program that meets these requirements:
# 1. Ask for the ticket number using the prompt Ticket:Assume it is greater than 0.
# 2. Use a while loop with % 10 and // 10 to look at each digit.
# 3. Count how many digits there are.
# 4. Count how many of the digits are even. Zero is even.
# 5. Output Digits: followed by the number of digits.
# 6. Output Even digits: followed by the number of even digits.
ticket_num = int(input("Ticket:"))
digits = 0
even_digits = 0
while ticket_num > 0:
    digit = ticket_num % 10
    digits += 1
    if digit % 2 == 0:
        even_digits += 1
    ticket_num = ticket_num // 10

print(f"Digits: {digits}")
print(f"Even digits: {even_digits}")