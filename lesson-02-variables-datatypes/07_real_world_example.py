# Lesson 02 - Part 7: Real-world example (Cloud + GenAI)
# Run: python lesson-02-variables-datatypes\07_real_world_example.py
#
# This is how everything from Lesson 02 shows up in a real project:
# a small script that prepares a request to an AI model about cloud errors.
# (We are not calling a real AI yet - you will do that in a later lesson.)

# Constants: settings that do not change
MODEL_NAME = "my-ai-model"          # which AI model to use
MAX_TOKENS = 500                    # max length of the AI's answer
PRICE_PER_1K_TOKENS = 0.015         # cost in dollars per 1000 tokens

# Variables: values for this run
region = "ap-south-1"               # str  - cloud region
service = "payments-api"            # str  - app name
error_count_text = "12"             # str  - values from config/env vars arrive as text
auto_restart = True                 # bool - a yes/no setting

# Type conversion: text -> number before doing math
error_count = int(error_count_text)

# Math: estimate the cost of one AI request
max_cost = (MAX_TOKENS / 1000) * PRICE_PER_1K_TOKENS

# f-strings: build the prompt (the message we send to the AI)
prompt = f"The service {service} in {region} had {error_count} errors in the last hour. Suggest next steps."

# f-strings: build a cloud resource name and a log message
bucket_name = f"prod-{service}-logs"

print("Bucket name :", bucket_name)
print("Auto restart:", auto_restart)
print("Prompt      :", prompt)
print(f"Model       : {MODEL_NAME}, max cost per request: ${max_cost:.4f}")
