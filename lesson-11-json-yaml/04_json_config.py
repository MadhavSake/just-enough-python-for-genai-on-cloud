# Lesson 11 - Part 4: JSON as a config file
# Run: python lesson-11-json-yaml\04_json_config.py

import json
from pathlib import Path

HERE = Path(__file__).parent

# Lesson 09 kept the prices INSIDE the code. Now they live in a file,
# so prices can change without touching the code.
def load_prices(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def monthly_cost(prices: dict, server_type: str, count: int = 1) -> float:
    price = prices["instances"][server_type]["price_per_hour"]
    return price * count * prices["hours_per_month"]

prices = load_prices(HERE / "sample_data" / "prices.json")
print(f"2 x m5.large: ${monthly_cost(prices, 'm5.large', 2):.2f}/month")

# Defaults + settings from a file (the file only lists what's different)
DEFAULTS = {"region": "ap-south-1", "replicas": 1, "log_level": "INFO"}
user_settings_text = '{"replicas": 3, "log_level": "WARNING"}'      # e.g. read from settings.json
settings = DEFAULTS | json.loads(user_settings_text)
print("Final settings:", settings)

# Save program state so it survives a restart
state_file = HERE / "output" / "state.json"
state_file.parent.mkdir(exist_ok=True)
state = {"last_run": "2026-12-12", "servers_checked": 42}
state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")
print("Restored state:", json.loads(state_file.read_text(encoding="utf-8")))
