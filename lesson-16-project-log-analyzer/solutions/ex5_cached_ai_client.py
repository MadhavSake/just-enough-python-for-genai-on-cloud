# Lesson 16 - Exercise 5 solution: Cache AI answers and keep the prompt under a token budget
# Run: python lesson-16-project-log-analyzer\solutions\ex5_cached_ai_client.py

import json
import sys
from pathlib import Path

PROJECT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT))

import mock_ai_server
from ai_client import AIClient, AIReply
from log_parser import read_logs
from log_stats import summarize
from prompt_builder import SYSTEM_PROMPT, build_prompt, estimate_tokens


class CachedAIClient(AIClient):
    """An AIClient that remembers answers in a JSON file: the same prompt is never paid for twice."""

    def __init__(self, *args, cache_file: Path, **kwargs):
        super().__init__(*args, **kwargs)
        self.cache_file = cache_file
        self.cache = json.loads(cache_file.read_text(encoding="utf-8")) if cache_file.exists() else {}

    def chat(self, system: str, prompt: str) -> AIReply:
        key = f"{self.model}|{system}|{prompt}"
        if key in self.cache:
            print("  (from cache - no API call)")
            return AIReply(**self.cache[key])
        reply = super().chat(system, prompt)          # the parent's chat() does the real call + retries
        self.cache[key] = {"text": reply.text, "input_tokens": reply.input_tokens,
                           "output_tokens": reply.output_tokens}
        self.cache_file.parent.mkdir(parents=True, exist_ok=True)
        self.cache_file.write_text(json.dumps(self.cache, indent=2), encoding="utf-8")
        return reply


def prompt_within_budget(project, entries, max_tokens: int, top: int = 5) -> tuple[str, int]:
    """Send fewer problem groups until the prompt fits the budget (at least 1)."""
    while True:
        prompt = build_prompt(project, summarize(entries, top=top))
        if estimate_tokens(SYSTEM_PROMPT + prompt) <= max_tokens or top == 1:
            return prompt, top
        top -= 1


entries = read_logs(PROJECT / "sample_logs").entries
prompt, used_top = prompt_within_budget("shop-platform", entries, max_tokens=250)
print(f"Prompt uses top {used_top} problems, about {estimate_tokens(SYSTEM_PROMPT + prompt)} tokens (budget 250)")

cache_file = PROJECT / "output" / "ai_cache.json"
cache_file.unlink(missing_ok=True)                    # start fresh for this demo
mock_ai_server.start_in_background()
client = CachedAIClient(mock_ai_server.BASE_URL, "demo-key", "demo-small", timeout=5, cache_file=cache_file)

for run in (1, 2):
    print(f"Run {run}:")
    reply = client.chat(SYSTEM_PROMPT, prompt)
    print("  " + reply.text.splitlines()[1][:70] + "...")
print(f"HTTP calls in total: {client.calls}")
client.close()
