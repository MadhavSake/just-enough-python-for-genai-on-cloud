# Lesson 02 - Exercise 4 solution: Job runtime converter
# Run: python lesson-02-variables-datatypes\solutions\ex4_time_converter.py

total_minutes = 135            # how long a job took

hours = total_minutes // 60    # whole hours
minutes = total_minutes % 60   # minutes left over

print(f"The job took {hours} hours and {minutes} minutes")   # 2 hours and 15 minutes
