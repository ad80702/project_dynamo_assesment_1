import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    """Loads the report so each test can check specific fields in it."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_total_requests():
    """Criterion 1: total_requests must equal the number of log lines (6)."""
    report = _load_report()
    assert report.get("total_requests") == 6, (
        f"expected total_requests == 6, got {report.get('total_requests')!r}"
    )


def test_unique_ips():
    """Criterion 2: unique_ips must equal the number of distinct client IPs (3)."""
    report = _load_report()
    assert report.get("unique_ips") == 3, (
        f"expected unique_ips == 3, got {report.get('unique_ips')!r}"
    )


def test_top_path():
    """Criterion 3: top_path must be the most frequently requested path (/index.html)."""
    report = _load_report()
    assert report.get("top_path") == "/index.html", (
        f"expected top_path == '/index.html', got {report.get('top_path')!r}"
    )