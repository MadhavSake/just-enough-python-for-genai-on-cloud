# Lesson 05 - Exercise 4 solution: Environment config
# Run: python lesson-05-if-else\solutions\ex4_env_config.py

VALID_ENVS = ("dev", "staging", "prod")
env_input = "  Staging "

env = env_input.strip().lower()

if env not in VALID_ENVS:
    print(f"Error: '{env}' is not valid. Use: {', '.join(VALID_ENVS)}")
else:
    if env == "prod":
        replicas = 3
        size = "large"
    elif env == "staging":
        replicas = 2
        size = "medium"
    else:
        replicas = 1
        size = "small"
    debug = "on" if env == "dev" else "off"
    print(f"Environment : {env}")
    print(f"Replicas    : {replicas}")
    print(f"Server size : {size}")
    print(f"Debug mode  : {debug}")
