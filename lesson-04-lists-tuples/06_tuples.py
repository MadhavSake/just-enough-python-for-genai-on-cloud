# Lesson 04 - Part 6: Tuples
# Run: python lesson-04-lists-tuples\06_tuples.py

# A tuple is like a list, but it CANNOT be changed (immutable).
# Use round brackets ( ).
location = ("ap-south-1", "Mumbai")
print(location)
print(location[0])                # ap-south-1
print(len(location))              # 2

# location[0] = "us-east-1"       # TypeError: tuples can't be changed

# Use tuples for values that belong together and should not change
VALID_ENVS = ("dev", "staging", "prod")
print("prod" in VALID_ENVS)       # True

# Unpacking: put each item into its own variable
region, city = location
print(region, "-", city)          # ap-south-1 - Mumbai

# A tuple with ONE item needs a comma
single = ("prod",)
not_a_tuple = ("prod")
print(type(single))               # <class 'tuple'>
print(type(not_a_tuple))          # <class 'str'>

# Convert between list and tuple
envs_list = list(VALID_ENVS)
envs_list.append("test")
print(envs_list)                  # ['dev', 'staging', 'prod', 'test']
print(tuple(envs_list))           # ('dev', 'staging', 'prod', 'test')
