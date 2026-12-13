r"""Step 1: load config.yaml and check every value before the program uses it.

Run it alone: python lesson-16-project-log-analyzer\config_loader.py
"""

from dataclasses import dataclass
from pathlib import Path

import yaml

from log_parser import LEVELS


class ConfigError(Exception):
    """The config file is missing, is not valid YAML, or has a bad value."""


@dataclass
class AISettings:
    enabled: bool
    base_url: str
    model: str
    timeout_seconds: float
    max_retries: int
    start_mock_server: bool


@dataclass
class Config:
    project: str
    logs_folder: Path
    log_pattern: str
    min_level: str
    top_problems: int
    output_folder: Path
    ai: AISettings


def load_config(path: Path) -> Config:
    path = Path(path)
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ConfigError(f"config file not found: {path}") from None
    except yaml.YAMLError as error:
        raise ConfigError(f"{path.name} is not valid YAML: {error}") from None
    if not isinstance(data, dict):
        raise ConfigError(f"{path.name} must contain 'key: value' settings")

    base = path.parent              # relative paths are relative to the CONFIG FILE, not to where you run from
    ai = data.get("ai") or {}
    try:
        config = Config(
            project=str(data["project"]),
            logs_folder=(base / data["logs_folder"]).resolve(),
            log_pattern=str(data.get("log_pattern", "*.log")),
            min_level=str(data.get("min_level", "WARNING")).upper(),
            top_problems=int(data.get("top_problems", 5)),
            output_folder=(base / data.get("output_folder", "output")).resolve(),
            ai=AISettings(
                enabled=bool(ai.get("enabled", False)),
                base_url=str(ai.get("base_url", "")).rstrip("/"),
                model=str(ai.get("model", "")),
                timeout_seconds=float(ai.get("timeout_seconds", 10)),
                max_retries=int(ai.get("max_retries", 3)),
                start_mock_server=bool(ai.get("start_mock_server", False)),
            ),
        )
    except KeyError as error:
        raise ConfigError(f"missing required setting: {error}") from None
    except (TypeError, ValueError) as error:
        raise ConfigError(f"bad value in {path.name}: {error}") from None

    check_config(config)
    return config


def check_config(config: Config) -> None:
    """Collect ALL problems first, so the user can fix them in one go."""
    problems = []
    if config.min_level not in LEVELS:
        problems.append(f"min_level must be one of {LEVELS}, got {config.min_level!r}")
    if config.top_problems < 1:
        problems.append("top_problems must be 1 or more")
    if not config.logs_folder.is_dir():
        problems.append(f"logs_folder not found: {config.logs_folder}")
    if config.ai.enabled:
        if not config.ai.base_url.startswith(("http://", "https://")):
            problems.append("ai.base_url must start with http:// or https://")
        if not config.ai.model:
            problems.append("ai.model is empty")
        if config.ai.timeout_seconds <= 0:
            problems.append("ai.timeout_seconds must be more than 0")
        if config.ai.max_retries < 0:
            problems.append("ai.max_retries cannot be negative")
    if problems:
        raise ConfigError("\n  - " + "\n  - ".join(problems))


if __name__ == "__main__":
    here = Path(__file__).parent
    config = load_config(here / "config.yaml")
    print(f"Project : {config.project}")
    print(f"Logs    : {config.logs_folder.name}/{config.log_pattern}")
    print(f"Problems: {config.min_level} and above, top {config.top_problems}")
    print(f"AI      : enabled={config.ai.enabled}, model={config.ai.model}")

    # A broken config, to see the checks work
    bad = here / "output" / "bad_config.yaml"
    bad.parent.mkdir(exist_ok=True)
    bad.write_text("project: demo\nlogs_folder: nowhere\nmin_level: LOUD\nai:\n  enabled: true\n  base_url: localhost\n  model: m\n")
    try:
        load_config(bad)
    except ConfigError as error:
        print(f"Config error: {error}")
