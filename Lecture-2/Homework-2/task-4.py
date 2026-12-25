player = input("Player: ")
coins = int(input("Coins: "))
time_bonus = float(input("Time bonus: "))
score = coins * 10 + time_bonus
print(f"{player} scored {score} points")
print(f"Type of score: {type(score)}")