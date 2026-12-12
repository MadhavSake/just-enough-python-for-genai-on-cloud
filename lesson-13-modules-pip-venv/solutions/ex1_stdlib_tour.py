# Lesson 13 - Exercise 1 solution: A tour of the standard library
# Run: python lesson-13-modules-pip-venv\solutions\ex1_stdlib_tour.py

import math
import random
import statistics
from datetime import date

today = date(2026, 12, 12)
exam = date(2027, 2, 1)
print(f"Days until the exam: {(exam - today).days}")

apps, apps_per_server = 23, 4
print(f"Servers needed for {apps} apps: {math.ceil(apps / apps_per_server)}")

response_times = [210, 180, 950, 200, 190, 205]
print(f"Mean: {statistics.mean(response_times):.1f} ms | Median: {statistics.median(response_times)} ms")

random.seed(7)
print("On-call this week:", random.choice(["Asha", "Ravi", "Meera", "Arjun"]))
