import json
from pathlib import Path


def load_report():
    """Load the generated report.json."""
    with open("/app/report.json") as f:
        return json.load(f)


def test_report_exists():
    """Success criterion 4: report.json is created."""
    assert Path("/app/report.json").exists(), "report.json does not exist"


def test_total_requests():
    """Success criterion 1: total_requests matches number of log entries."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: unique_ips matches number of distinct client IPs."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"