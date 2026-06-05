import re
from dataclasses import dataclass
from datetime import datetime


@dataclass
class LogEntry:
    timestamp: datetime
    level: str
    message: str
    raw: str


def parse_log_file(filepath: str) -> list[LogEntry]:
    """Parse a log file and return a list of LogEntry objects."""
    entries = []
    
    # Supports common log format: 2024-01-01 12:00:00 [ERROR] Something happened
    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})\s+\[?(INFO|WARNING|ERROR|DEBUG|CRITICAL)\]?\s+(.*)"
    )

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            match = pattern.match(line)
            if match:
                timestamp_str, level, message = match.groups()
                timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
                entries.append(LogEntry(timestamp=timestamp, level=level, message=message, raw=line))

    return entries
