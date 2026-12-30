import re
from collections import Counter
from pathlib import Path

LEVEL_RE = re.compile(r"\b(DEBUG|INFO|NOTICE|WARN|WARNING|ERROR|CRITICAL|FATAL)\b", re.I)

def analyze_lines(lines, pattern=None, max_matches=100):
    """Analyze an iterable of lines without retaining the complete input."""
    if max_matches < 0:
        raise ValueError("max_matches must be zero or greater")
    counts = Counter()
    matches = []
    regex = re.compile(pattern, re.I) if pattern else None
    total = 0
    for number, line in enumerate(lines, 1):
        total += 1
        found = LEVEL_RE.search(line)
        if found:
            level = found.group(1).upper()
            if level == "WARNING":
                level = "WARN"
            if level == "FATAL":
                level = "CRITICAL"
            counts[level] += 1
        if regex and len(matches) < max_matches and regex.search(line):
            matches.append({"line": number, "text": line.rstrip("\r\n")})
    return {"total_lines": total, "levels": dict(sorted(counts.items())), "matches": matches}

def analyze_file(path, pattern=None, max_matches=100):
    with Path(path).open("r", encoding="utf-8", errors="replace") as handle:
        return analyze_lines(handle, pattern, max_matches=max_matches)
