# Lesson 07 - Exercise 1 solution: Student profile
# Run: python lesson-07-dicts-sets\solutions\ex1_student_profile.py

student = {"name": "Alex", "age": 21, "course": "Python"}

student["age"] = 22                  # change
student["city"] = "Pune"             # add
email = student.get("email", "not provided")

for key, value in student.items():
    print(f"{key:<7}: {value}")
print(f"email  : {email}")
print(f"Fields : {len(student)}")
