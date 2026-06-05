from collections import Counter
from datetime import datetime
from .parser import LogEntry


def analyze_logs(entries: list[LogEntry]) -> dict:
    """Analyze log entries and return a summary dictionary."""

    if not entries:
        return {}

    level_counts = Counter(entry.level for entry in entries)

    errors = [e for e in entries if e.level == "ERROR"]
    warnings = [e for e in entries if e.level == "WARNING"]
    criticals = [e for e in entries if e.level == "CRITICAL"]

    timestamps = [e.timestamp for e in entries]
    start_time = min(timestamps)
    end_time = max(timestamps)

    # Find most common error messages
    error_messages = Counter(e.message for e in errors)
    top_errors = error_messages.most_common(5)

    return {
        "total_entries": len(entries),
        "level_counts": dict(level_counts),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "critical_count": len(criticals),
        "start_time": start_time,
        "end_time": end_time,
        "duration": end_time - start_time,
        "top_errors": top_errors,
        "errors": errors,
        "warnings": warnings,
        "criticals": criticals,
    }
