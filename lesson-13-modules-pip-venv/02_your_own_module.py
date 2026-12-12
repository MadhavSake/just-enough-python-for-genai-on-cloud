# Lesson 13 - Part 2: Importing your own module
# Run: python lesson-13-modules-pip-venv\02_your_own_module.py

# cloud_utils.py is in the SAME folder as this file, so Python can find it.
import cloud_utils

print(f"${cloud_utils.monthly_cost(0.096, 2):.2f}")
print(cloud_utils.resource_name(" Staging ", "Search API", "logs"))
print("Hours per month:", cloud_utils.HOURS_PER_MONTH)

# Or import just the names you need
from cloud_utils import monthly_cost, VALID_ENVS
print(f"${monthly_cost(0.0416, 3):.2f}", VALID_ENVS)

# When cloud_utils was imported, its "if __name__ == '__main__':" block did NOT run.
# Try it yourself: python lesson-13-modules-pip-venv\cloud_utils.py   <- now it runs.
print("Module name inside cloud_utils:", cloud_utils.__name__)   # 'cloud_utils', not '__main__'
