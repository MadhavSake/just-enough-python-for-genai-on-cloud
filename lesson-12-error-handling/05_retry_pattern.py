# Lesson 12 - Part 5: Retry with backoff
# Run: python lesson-12-error-handling\05_retry_pattern.py

import time

# Network calls to cloud services and AI models sometimes fail for a moment.
# Retrying after a short, growing wait ("backoff") usually fixes it.

# A fake API call that fails twice, then works (real calls fail randomly)
responses = iter([TimeoutError("timed out"), ConnectionError("connection reset"), "OK: 3 buckets"])

def flaky_api_call() -> str:
    result = next(responses)          # take the next planned outcome
    if isinstance(result, Exception):  # is it an exception object?
        raise result
    return result

MAX_ATTEMPTS = 4
delay = 0.1                           # seconds (real code often starts at 1 s)

for attempt in range(1, MAX_ATTEMPTS + 1):
    try:
        answer = flaky_api_call()
        print(f"Attempt {attempt}: success -> {answer}")
        break
    except (TimeoutError, ConnectionError) as error:
        print(f"Attempt {attempt}: {type(error).__name__} ({error}), waiting {delay:.1f}s")
        time.sleep(delay)
        delay *= 2                    # exponential backoff: 0.1, 0.2, 0.4 ...
else:
    print("All attempts failed")

# Only retry errors that can go away by themselves (timeouts, network problems).
# Don't retry errors that will never fix themselves (wrong password, invalid input).
