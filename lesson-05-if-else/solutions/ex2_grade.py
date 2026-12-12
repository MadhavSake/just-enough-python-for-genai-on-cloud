# Lesson 05 - Exercise 2 solution: Grade calculator
# Run: python lesson-05-if-else\solutions\ex2_grade.py

score = 82

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

result = "PASS" if score >= 60 else "FAIL"
print(f"Score: {score} | Grade: {grade} | Result: {result}")
