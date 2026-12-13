r"""Step 4: build the text we send to the AI - short, useful, and with secrets removed.

Run it alone: python lesson-16-project-log-analyzer\prompt_builder.py
"""

from log_stats import Summary

SYSTEM_PROMPT = (
    "You are a site reliability engineer. You get statistics from application logs. "
    "Explain the most likely root causes in at most 3 short bullet points, "
    "most important first, and suggest what to check next."
)

SECRET_KEYS = {"token", "password", "secret", "api_key", "apikey"}


def redact_word(word: str) -> str:
    key, sep, value = word.partition("=")        # "token=abc" -> ("token", "=", "abc")
    if sep and key.lower() in SECRET_KEYS:
        return f"{key}=<redacted>"
    text = value if sep else word
    if "@" in text and "." in text:
        return f"{key}=<email>" if sep else "<email>"
    if text.lower().startswith("sk-"):
        return f"{key}=<redacted>" if sep else "<redacted>"
    return word


def redact(text: str) -> str:
    """Remove secrets and personal data BEFORE any text leaves your computer."""
    return " ".join(redact_word(word) for word in text.split())


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)                # rough rule: about 4 characters per token


def build_prompt(project: str, summary: Summary) -> str:
    services = ", ".join(f"{name}={n}" for name, n in summary.problems_by_service.items())
    lines = [
        f"Project: {project}",
        f"Time window: {summary.first_problem} to {summary.last_problem}",
        f"Problems: {summary.problem_count} in {summary.group_count} groups",
        f"Problems by service: {services}",
        "Top problems:",
    ]
    for number, group in enumerate(summary.top_problems, start=1):
        lines.append(f"{number}. [{group.level} x{group.count}] services={','.join(group.services)} "
                     f"first={group.first_seen} | {group.pattern} | example: {redact(group.example)}")
    lines.append("What are the most likely root causes, and what should I check next?")
    return "\n".join(lines)


if __name__ == "__main__":
    from pathlib import Path
    from log_parser import read_logs
    from log_stats import summarize

    raw = "Invalid token for user=alex@example.com token=sk-live-9f8e7d6c5b4a"
    print(f"Before: {raw}")
    print(f"After : {redact(raw)}")

    result = read_logs(Path(__file__).parent / "sample_logs")
    prompt = build_prompt("shop-platform", summarize(result.entries, top=5))
    print("-" * 60)
    print(prompt)
    print("-" * 60)
    print(f"About {estimate_tokens(SYSTEM_PROMPT + prompt)} tokens")
