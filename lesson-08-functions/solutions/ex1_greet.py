# Lesson 08 - Exercise 1 solution: Greeting function
# Run: python lesson-08-functions\solutions\ex1_greet.py

def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

print(greet("Alex"))
print(greet("Asha", "Namaste"))
print(greet(greeting="Good morning", name="Ravi"))
