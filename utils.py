import re
from datetime import datetime


def extract_log_level(line):
    pattern = r"\b(INFO|ERROR|WARNING)\b"
    match = re.search(pattern, line)
    return match.group() if match else None


def extract_timestamp(line):
    try:
        timestamp_str = " ".join(line.split()[:2])
        return datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None
