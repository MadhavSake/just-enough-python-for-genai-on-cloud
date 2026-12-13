r"""Project #2: AI-assisted log analyzer.

Reads log files, finds and groups the problems, asks an AI for likely root causes,
and writes a report.

Run:  python lesson-16-project-log-analyzer\main.py
      python lesson-16-project-log-analyzer\main.py --no-ai          (skip the AI step)
      python lesson-16-project-log-analyzer\main.py my_config.yaml   (another config file)
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from ai_client import AIClient, AIError, AIReply
from config_loader import Config, ConfigError, load_config
from log_parser import read_logs
from log_stats import summarize
from prompt_builder import SYSTEM_PROMPT, build_prompt, estimate_tokens
from report_writer import build_data, build_markdown, save_report

HERE = Path(__file__).parent


def config_path_from_args(args: list[str]) -> Path:
    """The first argument that is not a --flag, or config.yaml next to this file."""
    names = [arg for arg in args if not arg.startswith("--")]
    return Path(names[0]) if names else HERE / "config.yaml"


def ask_ai(config: Config, prompt: str, args: list[str]) -> tuple[AIReply | None, str]:
    """Return (reply, "") on success, or (None, reason). The report works either way."""
    if "--no-ai" in args:
        return None, "skipped (--no-ai)"
    if not config.ai.enabled:
        return None, "skipped (ai.enabled is false)"
    if config.ai.start_mock_server:
        import mock_ai_server
        try:
            mock_ai_server.start_in_background()
        except OSError:
            pass                       # port already in use: a mock server is already running
    try:
        client = AIClient(config.ai.base_url, os.getenv("AI_API_KEY", ""), config.ai.model,
                          config.ai.timeout_seconds, config.ai.max_retries)
    except AIError as error:
        return None, f"skipped ({error})"
    print(f"Asking AI ({config.ai.model}, about {estimate_tokens(SYSTEM_PROMPT + prompt)} tokens)...")
    try:
        return client.chat(SYSTEM_PROMPT, prompt), ""
    except AIError as error:
        return None, f"failed ({error})"
    finally:
        client.close()


def main(args: list[str]) -> int:
    load_dotenv(HERE / ".env")
    try:
        config = load_config(config_path_from_args(args))
    except ConfigError as error:
        print(f"Config error: {error}")
        return 1

    print(f"== Log analyzer: {config.project} ==")
    result = read_logs(config.logs_folder, config.log_pattern)
    if not result.files:
        print(f"No files matching {config.log_pattern!r} in {config.logs_folder}")
        return 1
    print(f"Files    : {', '.join(result.files)}")
    print(f"Lines    : {result.lines_read} read, {len(result.entries)} parsed, {result.skipped} skipped")

    summary = summarize(result.entries, config.min_level, config.top_problems)
    print(f"Problems : {summary.problem_count} ({config.min_level} and above) in {summary.group_count} groups")
    print(f"Window   : {summary.first_problem} -> {summary.last_problem}")
    print("Top problems:")
    for number, g in enumerate(summary.top_problems, start=1):
        print(f"  {number}. [{g.level} x{g.count}] {g.pattern}  ({', '.join(g.services)})")

    reply, note = ask_ai(config, build_prompt(config.project, summary), args)
    if reply:
        print(reply.text)
    else:
        print(f"AI summary {note}")

    paths = save_report(config.output_folder,
                        build_markdown(config.project, result, summary, reply, note),
                        build_data(config.project, result, summary, reply, note))
    print("Report   :", ", ".join(f"{p.parent.name}/{p.name}" for p in paths))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
