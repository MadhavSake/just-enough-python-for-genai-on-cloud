r"""Step 6: write the results as a Markdown report (for people) and JSON (for programs).

Run it alone: python lesson-16-project-log-analyzer\report_writer.py
"""

import json
from dataclasses import asdict
from pathlib import Path

from ai_client import AIReply
from log_parser import ParseResult
from log_stats import Summary


def build_markdown(project: str, result: ParseResult, summary: Summary,
                   reply: AIReply | None, ai_note: str) -> str:
    lines = [
        f"# Log report: {project}",
        "",
        f"- **Time window:** {summary.first_problem} → {summary.last_problem}",
        f"- **Files:** {', '.join(result.files)}",
        f"- **Lines:** {result.lines_read} read, {result.skipped} skipped",
        f"- **Problems:** {summary.problem_count} in {summary.group_count} groups",
        "",
        "## Entries by level",
        "",
        "| Level | Count |",
        "|---|---:|",
    ]
    lines += [f"| {level} | {n} |" for level, n in summary.by_level.items()]
    lines += ["", "## Problems by service", "", "| Service | Problems |", "|---|---:|"]
    lines += [f"| {name} | {n} |" for name, n in summary.problems_by_service.items()]
    lines += ["", "## Top problems", "",
              "| # | Level | Count | Services | Pattern | First seen |", "|---:|---|---:|---|---|---|"]
    for number, g in enumerate(summary.top_problems, start=1):
        # backticks stop Markdown from treating <n> and <v> as HTML tags
        lines.append(f"| {number} | {g.level} | {g.count} | {', '.join(g.services)} "
                     f"| `{g.pattern}` | {g.first_seen} |")
    lines += ["", "## AI summary", ""]
    if reply:
        lines += [reply.text, "", f"_Tokens: {reply.input_tokens} in, {reply.output_tokens} out._"]
    else:
        lines.append(f"_AI summary {ai_note}._")
    return "\n".join(lines) + "\n"


def build_data(project: str, result: ParseResult, summary: Summary,
               reply: AIReply | None, ai_note: str) -> dict:
    return {
        "project": project,
        "files": result.files,
        "lines_read": result.lines_read,
        "skipped": result.skipped,
        "summary": asdict(summary),           # nested dataclasses become nested dicts
        "ai": asdict(reply) if reply else {"note": ai_note},
    }


def save_report(folder: Path, markdown: str, data: dict) -> tuple[Path, Path]:
    folder.mkdir(parents=True, exist_ok=True)
    md_path, json_path = folder / "report.md", folder / "summary.json"
    md_path.write_text(markdown, encoding="utf-8")
    json_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return md_path, json_path


if __name__ == "__main__":
    from log_parser import read_logs
    from log_stats import summarize

    here = Path(__file__).parent
    result = read_logs(here / "sample_logs")
    summary = summarize(result.entries, top=3)
    reply = AIReply("Likely root causes:\n- (example text)", 120, 15)
    md = build_markdown("demo", result, summary, reply, "")
    print(md)
    paths = save_report(here / "output", md, build_data("demo", result, summary, reply, ""))
    print("Saved:", *[p.name for p in paths])
