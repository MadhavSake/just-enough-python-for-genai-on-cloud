# Lesson 04 - Exercise 2 solution: Test scores
# Run: python lesson-04-lists-tuples\solutions\ex2_scores.py

scores = [72, 95, 88, 64, 91]

average = sum(scores) / len(scores)
top_2 = sorted(scores, reverse=True)[:2]

print(f"Highest: {max(scores)} | Lowest: {min(scores)}")
print(f"Average: {average:.1f}")
print(f"Top 2: {top_2}")
