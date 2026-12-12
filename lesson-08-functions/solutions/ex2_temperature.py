# Lesson 08 - Exercise 2 solution: Temperature functions
# Run: python lesson-08-functions\solutions\ex2_temperature.py

def c_to_f(celsius: float) -> float:
    return celsius * 9 / 5 + 32

def f_to_c(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9

for c in [0, 25, 36.6, 100]:
    print(f"{c:>5}°C = {c_to_f(c):>6.1f}°F")
print(f"98.6°F = {f_to_c(98.6):.1f}°C")
