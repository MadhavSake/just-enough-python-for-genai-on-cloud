# Lesson 09 - Exercise 1 solution: Add new server types to the catalog
# Run: python lesson-09-project-cost-estimator\solutions\ex1_new_instance_type.py
#
# In 05_cost_estimator.py, just add new entries to CATALOG - nothing else changes,
# because every function reads from the catalog. This is the benefit of good design.

CATALOG = {
    "t3.micro":  {"vcpu": 2, "memory_gb": 1,  "price_per_hour": 0.0104},
    "m5.large":  {"vcpu": 2, "memory_gb": 8,  "price_per_hour": 0.096},
    # New entries (example prices):
    "r5.large":  {"vcpu": 2, "memory_gb": 16, "price_per_hour": 0.126},
    "g4dn.xlarge": {"vcpu": 4, "memory_gb": 16, "price_per_hour": 0.526},   # GPU server, for AI work
}

for name, spec in CATALOG.items():
    print(f"{name:<12} {spec['vcpu']} vCPU  {spec['memory_gb']:>2} GB  ${spec['price_per_hour']:.4f}/hour")
