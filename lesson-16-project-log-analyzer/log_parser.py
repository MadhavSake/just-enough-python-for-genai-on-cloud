r"""Step 2: read log files and turn each line into a LogEntry object.

A log line looks like:
    2026-12-01 09:10:03 ERROR api Database connection refused host=db-1 port=5432
    <date>     <time>   <level> <service> <message ...>

Run it alone: python lesson-16-project-log-analyzer\log_parser.py
"""

from dataclasses import dataclass
from pathlib import Path

LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]   # lowest -> highest


@dataclass
class LogEntry:
    timestamp: str       # "2026-12-01 09:10:03" - this format sorts correctly as text
    level: str
    service: str
    message: str
    source: str          # the file it came from

    def severity(self) -> int:
        """0 for DEBUG ... 4 for CRITICAL, so levels can be compared with < and >."""
        return LEVELS.index(self.level)


@dataclass
class ParseResult:
    entries: list[LogEntry]
    files: list[str]
    lines_read: int
    skipped: int


def parse_line(line: str, source: str = "") -> LogEntry | None:
    """Return a LogEntry, or None if the line doesn't have the expected shape."""
    parts = line.strip().split(maxsplit=4)        # at most 5 pieces; the message keeps its spaces
    if len(parts) < 5:
        return None
    date, time, level, service, message = parts
    if level not in LEVELS or len(date) != 10 or date[4] != "-":
        return None
    return LogEntry(f"{date} {time}", level, service, message, source)


def read_logs(folder: Path, pattern: str = "*.log") -> ParseResult:
    """Read every matching file in the folder. Bad lines are counted, never a crash."""
    files = sorted(Path(folder).glob(pattern))
    entries: list[LogEntry] = []
    lines_read = skipped = 0
    for file in files:
        # errors="replace": a strange byte in a log file must not stop the whole report
        with open(file, encoding="utf-8", errors="replace") as f:
            for line in f:
                if not line.strip():
                    continue
                lines_read += 1
                entry = parse_line(line, file.name)
                if entry is None:
                    skipped += 1
                else:
                    entries.append(entry)
    return ParseResult(entries, [f.name for f in files], lines_read, skipped)


if __name__ == "__main__":
    print(parse_line("2026-12-01 09:10:03 ERROR api Database connection refused", "api.log"))
    print(parse_line("this line is broken"))

    result = read_logs(Path(__file__).parent / "sample_logs")
    print(f"Files: {result.files}")
    print(f"Lines: {result.lines_read} read, {len(result.entries)} parsed, {result.skipped} skipped")
    worst = max(result.entries, key=lambda e: e.severity())
    print(f"Worst entry: {worst.level} {worst.service}: {worst.message}")
