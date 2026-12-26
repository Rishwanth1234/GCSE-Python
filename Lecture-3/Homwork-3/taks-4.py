from Library import FINE_PER_DAY, MAX_FINE

days = int(input("Days late: "))

fine = days * FINE_PER_DAY

if fine > MAX_FINE:
    fine = MAX_FINE

print("Fine: $" + str(fine))