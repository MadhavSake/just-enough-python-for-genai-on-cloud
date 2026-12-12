# Lesson 02 - Part 4: Type conversion
# Run: python lesson-02-variables-datatypes\04_type_conversion.py

# Numbers typed by a user or read from a file arrive as text (str).
age_text = "20"
age_number = int(age_text)          # str -> int
print(age_number + 1)               # 21

# print(age_text + 1)               # Error! You can't add text and a number.
                                    # Remove the # at the start to see the error.

print(float("3.75"))                # str -> float : 3.75
print(str(100))                     # int -> str   : "100"
print(int(9.99))                    # float -> int : 9 (cuts the decimal, does not round)

# Check the types after converting
print(type(age_text), type(age_number))
