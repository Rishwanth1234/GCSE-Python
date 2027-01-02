# This program calculates the total, highest, lowest and average scores and ranks them
scores = [56, 78, 91, 64, 83]

total = sum(scores)
print("Total:", total)

best = max(scores)
print("Best:", best)

lowest = min(scores)
print("Lowest:", lowest)

average = total / len(scores)
print("Average:", average)

scores.sort(reverse=True)
print("Ranking:", scores)