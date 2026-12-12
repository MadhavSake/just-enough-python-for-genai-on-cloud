# Lesson 05 - Exercise 5 solution: AI response checker
# Run: python lesson-05-if-else\solutions\ex5_ai_response_check.py

MAX_LENGTH = 60

ai_answer = "\n  The deployment failed because the container ran out of memory.  "
confidence_text = "8"          # the AI was asked to rate itself from 1 to 10

answer = ai_answer.strip()

# 1. Check the answer text
if not answer:
    print("Status: EMPTY - ask the AI again")
elif "password" in answer.lower() or "api key" in answer.lower():
    print("Status: BLOCKED - may contain sensitive data")
elif len(answer) > MAX_LENGTH:
    print("Status: OK (shortened)")
    print("Answer:", answer[:MAX_LENGTH] + "...")
else:
    print("Status: OK")
    print("Answer:", answer)

# 2. Check the confidence score (it arrives as text!)
if confidence_text.isdigit():
    confidence = int(confidence_text)
    if confidence >= 7:
        level = "HIGH"
    elif confidence >= 4:
        level = "MEDIUM"
    else:
        level = "LOW"
    print(f"Confidence: {confidence}/10 ({level})")
else:
    print(f"Confidence: invalid value '{confidence_text}'")
