# Lesson 09 - Part 2 (Step 1): The price catalog
# Run: python lesson-09-project-cost-estimator\02_step1_catalog.py

# EXAMPLE prices in dollars per hour - real prices change by region and over time.
# Always check the cloud provider's pricing page for real numbers.
CATALOG = {
    "t3.micro":  {"vcpu": 2, "memory_gb": 1,  "price_per_hour": 0.0104},
    "t3.small":  {"vcpu": 2, "memory_gb": 2,  "price_per_hour": 0.0208},
    "t3.medium": {"vcpu": 2, "memory_gb": 4,  "price_per_hour": 0.0416},
    "m5.large":  {"vcpu": 2, "memory_gb": 8,  "price_per_hour": 0.096},
    "c5.xlarge": {"vcpu": 4, "memory_gb": 8,  "price_per_hour": 0.17},
}

def show_catalog(catalog: dict) -> None:
    """Print the catalog as a numbered table."""
    print(f"{'#':<3}{'Type':<11}{'vCPU':>5}{'RAM':>6}{'$/hour':>9}")
    for i, (name, spec) in enumerate(catalog.items(), start=1):
        print(f"{i:<3}{name:<11}{spec['vcpu']:>5}{spec['memory_gb']:>4}GB{spec['price_per_hour']:>9.4f}")

show_catalog(CATALOG)

# The catalog is a dict of dicts, so looking up a price is easy:
print("\nPrice of m5.large:", CATALOG["m5.large"]["price_per_hour"])
