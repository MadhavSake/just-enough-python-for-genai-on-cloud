# Lesson 12 - Part 3: else and finally
# Run: python lesson-12-error-handling\03_else_finally.py

def parse_replicas(text: str) -> None:
    print(f"Parsing {text!r}")
    try:
        replicas = int(text)
    except ValueError:
        print("  except : not a whole number")
    else:
        # runs ONLY if the try block had NO exception
        print(f"  else   : OK, {replicas} replicas")
    finally:
        # runs ALWAYS - error or not. Use it for cleanup.
        print("  finally: done checking")

parse_replicas("3")
parse_replicas("three")

# Real use of finally: always release something, even when an error happens
connection_open = False
try:
    connection_open = True
    print("Connected to database")
    raise TimeoutError("query took too long")     # simulate a failure
except TimeoutError as error:
    print("Query failed:", error)
finally:
    connection_open = False
    print("Connection closed:", not connection_open)

# Remember: "with open(...)" (Lesson 10) is a built-in try/finally that always closes the file.
