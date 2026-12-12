# Lesson 12 - Exercise 4 solution: A reusable retry function
# Run: python lesson-12-error-handling\solutions\ex4_retry_with_backoff.py

import time

def retry(func, attempts: int = 4, base_delay: float = 0.05):
    """Call func(). On TimeoutError/ConnectionError, wait and try again (delay doubles)."""
    delay = base_delay
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except (TimeoutError, ConnectionError) as error:
            if attempt == attempts:
                raise
            print(f"  attempt {attempt} failed ({type(error).__name__}), retrying in {delay:.2f}s")
            time.sleep(delay)
            delay *= 2

def make_flaky(failures: int, result: str):
    """Build a fake function that fails `failures` times, then returns `result`."""
    state = {"calls": 0}
    def call():
        state["calls"] += 1
        if state["calls"] <= failures:
            raise TimeoutError("timed out")
        return result
    return call

print("Service A (fails 2 times):")
print("  result:", retry(make_flaky(2, "deployed")))

print("Service B (fails 10 times):")
try:
    retry(make_flaky(10, "never"))
except TimeoutError:
    print("  gave up after 4 attempts")
