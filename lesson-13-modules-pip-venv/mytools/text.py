"""Text helpers."""


def clean_name(text: str) -> str:
    """'  Payments API ' -> 'payments-api'"""
    return "-".join(text.lower().split())


def mask_secret(secret: str, visible: int = 4) -> str:
    """Hide all but the last few characters of a secret, e.g. an API key."""
    if len(secret) <= visible:
        return "*" * len(secret)
    return "*" * (len(secret) - visible) + secret[-visible:]
