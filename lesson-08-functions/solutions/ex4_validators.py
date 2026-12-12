# Lesson 08 - Exercise 4 solution: Config validator
# Run: python lesson-08-functions\solutions\ex4_validators.py

VALID_ENVS = ("dev", "staging", "prod")

def is_valid_env(env: str) -> bool:
    return env.strip().lower() in VALID_ENVS

def is_valid_port(port_text: str) -> bool:
    return port_text.isdigit() and 1 <= int(port_text) <= 65535

def validate_config(config: dict) -> list[str]:
    """Return a list of error messages. An empty list means the config is valid."""
    errors = []
    for key in ("app", "env", "port"):
        if key not in config:
            errors.append(f"missing '{key}'")
    if "env" in config and not is_valid_env(config["env"]):
        errors.append(f"invalid env '{config['env']}'")
    if "port" in config and not is_valid_port(config["port"]):
        errors.append(f"invalid port '{config['port']}'")
    return errors

configs = [
    {"app": "payments", "env": "prod", "port": "8080"},
    {"app": "search", "env": "qa", "port": "99999"},
    {"env": "dev", "port": "abc"},
]
for config in configs:
    errors = validate_config(config)
    name = config.get("app", "<no name>")
    if errors:
        print(f"{name:<10} INVALID: {'; '.join(errors)}")
    else:
        print(f"{name:<10} OK")
