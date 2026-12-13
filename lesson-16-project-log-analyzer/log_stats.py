r"""Step 3: turn many log entries into a short summary - counts and the top problems.

Run it alone: python lesson-16-project-log-analyzer\log_stats.py
"""

from dataclasses import dataclass, field

from log_parser import LEVELS, LogEntry


def normalize(message: str) -> str:
    """Hide the parts that change (numbers, ids, values) so similar errors group together.

    "Job 881 failed: timeout after 30s"  ->  "Job <n> failed: timeout after <n>"
    "refused host=db-1 port=5432"        ->  "refused host=<v> port=<v>"
    """
    words = []
    for word in message.split():
        if "=" in word:
            key = word.split("=", 1)[0]
            words.append(f"{key}=<v>")
        elif any(ch.isdigit() for ch in word):
            words.append("<n>")
        else:
            words.append(word)
    return " ".join(words)


@dataclass
class ProblemGroup:
    pattern: str
    level: str                   # the highest level seen in this group
    count: int
    services: list[str]
    first_seen: str
    last_seen: str
    example: str                 # one real message, for context


@dataclass
class Summary:
    total_entries: int
    by_level: dict[str, int]
    problem_count: int
    problems_by_service: dict[str, int]
    first_problem: str
    last_problem: str
    group_count: int
    top_problems: list[ProblemGroup] = field(default_factory=list)


def summarize(entries: list[LogEntry], min_level: str = "WARNING", top: int = 5) -> Summary:
    min_rank = LEVELS.index(min_level)
    by_level = {level: 0 for level in LEVELS}
    by_service: dict[str, int] = {}
    groups: dict[str, ProblemGroup] = {}

    for entry in entries:
        by_level[entry.level] += 1
        if entry.severity() < min_rank:
            continue
        by_service[entry.service] = by_service.get(entry.service, 0) + 1

        pattern = normalize(entry.message)
        group = groups.get(pattern)
        if group is None:
            groups[pattern] = ProblemGroup(pattern, entry.level, 1, [entry.service],
                                           entry.timestamp, entry.timestamp, entry.message)
            continue
        group.count += 1
        if entry.service not in group.services:
            group.services.append(entry.service)
        if entry.severity() > LEVELS.index(group.level):
            group.level = entry.level
        group.first_seen = min(group.first_seen, entry.timestamp)
        group.last_seen = max(group.last_seen, entry.timestamp)

    # Most serious first, then most frequent, then earliest
    ranked = sorted(groups.values(),
                    key=lambda g: (-LEVELS.index(g.level), -g.count, g.first_seen))
    problems = list(groups.values())
    return Summary(
        total_entries=len(entries),
        by_level={level: n for level, n in by_level.items() if n},
        problem_count=sum(by_service.values()),
        problems_by_service=dict(sorted(by_service.items(), key=lambda item: -item[1])),
        first_problem=min((g.first_seen for g in problems), default=""),
        last_problem=max((g.last_seen for g in problems), default=""),
        group_count=len(groups),
        top_problems=ranked[:top],
    )


if __name__ == "__main__":
    from pathlib import Path
    from log_parser import read_logs

    print(normalize("Job 881 failed: timeout after 30s calling payments"))
    print(normalize("Database connection refused host=db-1 port=5432"))

    result = read_logs(Path(__file__).parent / "sample_logs")
    summary = summarize(result.entries, "WARNING", top=3)
    print(f"By level  : {summary.by_level}")
    print(f"Problems  : {summary.problem_count} in {summary.group_count} groups -> {summary.problems_by_service}")
    for g in summary.top_problems:
        print(f"  [{g.level} x{g.count}] {g.pattern}")
