# Lesson 13 - Exercise 2 solution: Use your own module
# Run: python lesson-13-modules-pip-venv\solutions\ex2_my_module.py

import text_helpers
from text_helpers import shorten

answer = "Your pod restarts because it runs out of memory. Increase the memory limit."
print("Words  :", text_helpers.word_count(answer))
print("Preview:", shorten(answer))
print("Preview (50):", shorten(answer, 50))
