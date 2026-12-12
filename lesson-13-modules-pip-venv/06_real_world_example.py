# Lesson 13 - Part 6: Real-world example - app settings from the environment
# Run: python lesson-13-modules-pip-venv\06_real_world_example.py

import os
from pathlib import Path

from mytools import clean_name, mask_secret, monthly_cost

HERE = Path(__file__).parent
VALID_ENVS = ("dev", "staging", "prod")


class SettingsError(Exception):
    """A required setting is missing or invalid."""


def to_bool(text: str) -> bool:
    return text.strip().lower() in ("1", "true", "yes", "on")


def load_settings() -> dict:
    """Read settings from environment variables (and .env if python-dotenv is installed)."""
    try:
        from dotenv import load_dotenv
        env_file = HERE / ".env"
        load_dotenv(env_file if env_file.exists() else HERE / ".env.example")
    except ImportError:
        pass                                     # fine: use the real environment only

    env = os.getenv("APP_ENV", "dev").strip().lower()
    if env not in VALID_ENVS:
        raise SettingsError(f"APP_ENV must be one of {VALID_ENVS}, got {env!r}")

    try:
        replicas = int(os.getenv("REPLICAS", "1"))
        temperature = float(os.getenv("AI_TEMPERATURE", "0.7"))
    except ValueError as error:
        raise SettingsError(f"bad number in settings: {error}") from None

    api_key = os.getenv("AI_API_KEY")
    if not api_key:
        raise SettingsError("AI_API_KEY is required")

    return {
        "env": env,
        "replicas": replicas,
        "debug": to_bool(os.getenv("DEBUG", "false")),
        "ai": {"model": os.getenv("AI_MODEL", "small-model"), "temperature": temperature},
        "api_key": api_key,
    }


try:
    settings = load_settings()
except SettingsError as error:
    print("Cannot start:", error)
else:
    print(f"Environment : {settings['env']} (debug={settings['debug']})")
    print(f"Replicas    : {settings['replicas']} -> ${monthly_cost(0.0416, settings['replicas']):.2f}/month")
    print(f"AI request  : {settings['ai']}")
    print(f"API key     : {mask_secret(settings['api_key'])}")
    print(f"Bucket name : {settings['env']}-{clean_name('Payments API')}-logs")
