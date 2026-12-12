"""Load prices from JSON and calculate costs. Hours can be changed with an env variable."""

import json
import os
from pathlib import Path

DEFAULT_PRICES = Path(__file__).parent / "prices.json"


def load_prices(path: Path = DEFAULT_PRICES) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def monthly_cost(prices: dict, server_type: str, count: int = 1) -> float:
    if server_type not in prices:
        raise KeyError(f"unknown server type {server_type!r}; choose from {sorted(prices)}")
    hours = int(os.getenv("HOURS_PER_MONTH", "730"))
    return prices[server_type] * count * hours
