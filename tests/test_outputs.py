import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def _expected():
    """Recompute the ground-truth stats directly from access.log."""
    paths, ips, total = Counter(), set(), 0
    with LOG.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_path = paths.most_common(1)[0][0] if paths else None
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


def test_total_requests():
    """instruction.md criterion 1: total_requests (integer) — the number of
    non-empty lines in the log."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == _expected()["total_requests"]


def test_unique_ips():
    """instruction.md criterion 2: unique_ips (integer) — the count of
    distinct client IPs (first whitespace-delimited field of each line)."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == _expected()["unique_ips"]


def test_top_path():
    """instruction.md criterion 3: top_path (string) — the request path
    that appears most often across all requests."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == _expected()["top_path"]