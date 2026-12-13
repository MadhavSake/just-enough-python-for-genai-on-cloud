# Lesson 15 - Part 1: You've been using objects all along
# Run: python lesson-15-classes\01_objects_everywhere.py

from pathlib import Path

# Every value in Python is an OBJECT. An object has:
#   - data (attributes)        -> read with  object.name
#   - actions (methods)        -> call with  object.name()
# The CLASS is the blueprint that says what data and actions an object has.

text = "payments-api"
print(type(text))                 # <class 'str'>  -> text is an object of class str
print(text.upper())               # .upper() is a METHOD of the str class

servers = ["web-1", "db-1"]
print(type(servers))              # <class 'list'>
servers.append("cache-1")         # .append() is a method of the list class

path = Path("reports") / "cost.csv"
print(type(path).__name__)        # PosixPath or WindowsPath - a class from pathlib
print(path.suffix)                # .suffix is an ATTRIBUTE (data, no brackets)
print(path.with_suffix(".json"))  # .with_suffix() is a METHOD (an action, with brackets)

# Many objects can come from ONE class - each with its own data
a = "web"
b = "db"
print(type(a) is type(b))         # True: same class (str)...
print(a.upper(), b.upper())       # ...but different data

# This is exactly what SDKs look like (you'll write these in later lessons):
#   client = boto3.client("s3")        <- create an object from a class
#   client.list_buckets()              <- call one of its methods
#   session = requests.Session()       <- Lesson 14: Session is a class too!
#   session.headers                    <- one of its attributes
