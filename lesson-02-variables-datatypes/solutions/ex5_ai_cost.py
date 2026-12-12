# Lesson 02 - Exercise 5 solution: AI request cost estimator
# Run: python lesson-02-variables-datatypes\solutions\ex5_ai_cost.py

# Constants: prices in dollars per 1000 tokens
INPUT_PRICE_PER_1K = 0.003
OUTPUT_PRICE_PER_1K = 0.015
DAYS_PER_MONTH = 30

# These values arrive as text (for example, from a settings file)
input_tokens_text = "1200"
output_tokens_text = "350"
requests_per_day_text = "1000"

# Type conversion: text -> int
input_tokens = int(input_tokens_text)
output_tokens = int(output_tokens_text)
requests_per_day = int(requests_per_day_text)

# Math
input_cost = input_tokens / 1000 * INPUT_PRICE_PER_1K
output_cost = output_tokens / 1000 * OUTPUT_PRICE_PER_1K
cost_per_request = input_cost + output_cost
monthly_cost = cost_per_request * requests_per_day * DAYS_PER_MONTH
output_share = output_cost / cost_per_request

# f-strings with formatting
print(f"Cost per request : ${cost_per_request:.5f}")    # $0.00885
print(f"Monthly cost     : ${monthly_cost:,.2f}")       # $265.50
print(f"Output share     : {output_share:.1%}")         # 59.3%
