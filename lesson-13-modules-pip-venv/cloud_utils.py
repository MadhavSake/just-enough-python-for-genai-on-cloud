"""cloud_utils - small helper functions you can import into other files.

This file is a MODULE: it's meant to be imported, not run directly.
"""

HOURS_PER_MONTH = 730
VALID_ENVS = ("dev", "staging", "prod")


def monthly_cost(price_per_hour: float, count: int = 1) -> float:
    """Monthly cost for `count` servers."""
    return price_per_hour * count * HOURS_PER_MONTH


def resource_name(env: str, app: str, kind: str) -> str:
    """Build a clean, lowercase cloud resource name."""
    env = env.strip().lower()
    if env not in VALID_ENVS:
        raise ValueError(f"Unknown environment: {env}")
    return f"{env}-{app.strip().lower().replace(' ', '-')}-{kind}"


# This block runs ONLY when you run this file directly - not when it's imported.
if __name__ == "__main__":
    print("Testing cloud_utils...")
    print(monthly_cost(0.1, 2))
    print(resource_name("PROD", "Payments API", "bucket"))
