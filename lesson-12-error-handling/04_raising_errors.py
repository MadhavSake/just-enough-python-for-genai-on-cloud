# Lesson 12 - Part 4: Raising your own errors
# Run: python lesson-12-error-handling\04_raising_errors.py

VALID_ENVS = ("dev", "staging", "prod")

# raise stops the function and sends an error to the caller.
# Use it when your function gets input it cannot work with.
def monthly_cost(price_per_hour: float, count: int) -> float:
    if price_per_hour < 0:
        raise ValueError(f"price cannot be negative: {price_per_hour}")
    if count < 1:
        raise ValueError(f"count must be at least 1: {count}")
    return price_per_hour * count * 730

print(f"${monthly_cost(0.1, 2):.2f}")
try:
    monthly_cost(-0.1, 2)
except ValueError as error:
    print("Rejected:", error)

# Your own exception type: a class that "inherits" from Exception.
# (Classes come in Lesson 15 - for now, copy this 2-line pattern.)
class ConfigError(Exception):
    """Raised when a config is invalid."""

def validate_config(config: dict) -> None:
    for key in ("app", "env"):
        if key not in config:
            raise ConfigError(f"missing required key '{key}'")
    if config["env"] not in VALID_ENVS:
        raise ConfigError(f"invalid env '{config['env']}'")

for config in [{"app": "api", "env": "prod"}, {"app": "api"}, {"app": "api", "env": "qa"}]:
    try:
        validate_config(config)
        print("Valid:  ", config)
    except ConfigError as error:
        print("Invalid:", error)

# Re-raise: handle part of the problem (e.g. log it), then let it continue upward
def load_port(text: str) -> int:
    try:
        return int(text)
    except ValueError:
        print(f"  (logging) bad port value: {text!r}")
        raise                       # re-raise the same exception

try:
    load_port("80a")
except ValueError as error:
    print("Caller also saw:", error)
