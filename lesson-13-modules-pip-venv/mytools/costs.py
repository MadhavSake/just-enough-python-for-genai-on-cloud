"""Cost calculations."""

HOURS_PER_MONTH = 730


def monthly_cost(price_per_hour: float, count: int = 1) -> float:
    return price_per_hour * count * HOURS_PER_MONTH


def yearly_cost(price_per_hour: float, count: int = 1) -> float:
    return monthly_cost(price_per_hour, count) * 12
