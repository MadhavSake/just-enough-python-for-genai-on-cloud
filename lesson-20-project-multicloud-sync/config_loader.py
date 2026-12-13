r"""Step 3: load config.yaml, fill in ${ENV_VARS}, and check everything."""

import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml

PROVIDERS = ("local", "s3", "gcs")


class ConfigError(Exception):
    """The config file is missing or has a bad value."""


@dataclass
class Target:
    name: str
    provider: str
    location: str
    prefix: str = ""
    enabled: bool = True


@dataclass
class Config:
    source_folder: Path
    exclude: list[str]
    targets: list[Target]
    delete_extra: bool = False
    base: Path = field(default=Path("."))


def load_config(path: Path) -> Config:
    path = Path(path)
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except FileNotFoundError:
        raise ConfigError(f"config file not found: {path}") from None
    except yaml.YAMLError as error:
        raise ConfigError(f"{path.name} is not valid YAML: {error}") from None

    base = path.parent
    problems, targets = [], []
    for number, raw in enumerate(data.get("targets") or [], start=1):
        name = str(raw.get("name", f"target-{number}"))
        location = os.path.expandvars(str(raw.get("location", "")))   # "${SYNC_S3_BUCKET}" -> its value
        target = Target(name=name, provider=str(raw.get("provider", "")).lower(), location=location,
                        prefix=str(raw.get("prefix", "")), enabled=bool(raw.get("enabled", True)))
        if target.prefix and not target.prefix.endswith("/"):
            target.prefix += "/"
        if target.provider not in PROVIDERS:
            problems.append(f"{name}: provider must be one of {PROVIDERS}, got {target.provider!r}")
        if target.enabled and (not location or "${" in location):
            problems.append(f"{name}: location is empty or an environment variable is not set ({raw.get('location')})")
        targets.append(target)

    names = [t.name for t in targets]
    if len(names) != len(set(names)):
        problems.append("target names must be unique")
    source = (base / str(data.get("source_folder", ""))).resolve()
    if not source.is_dir():
        problems.append(f"source_folder not found: {source}")
    if not any(t.enabled for t in targets):
        problems.append("no enabled targets")
    if problems:
        raise ConfigError("\n  - " + "\n  - ".join(problems))

    return Config(source_folder=source, exclude=list(data.get("exclude") or []), targets=targets,
                  delete_extra=bool((data.get("safety") or {}).get("delete_extra", False)), base=base)
