import json
from pathlib import Path

def test_report_has_correct_fields():
    """The report contains total_requests, unique_ips, and top_page fields."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "total_requests" in data, "missing total_requests"
    assert "unique_ips" in data, "missing unique_ips"
    assert "top_page" in data, "missing top_page"

def test_report_total_requests():
    """The total_requests value is a positive integer."""
    data = json.loads(Path("/app/report.json").read_text())
    assert isinstance(data["total_requests"], int), "total_requests must be int"
    assert data["total_requests"] > 0, "total_requests must be > 0"

def test_report_unique_ips():
    """The unique_ips value is a positive integer."""
    data = json.loads(Path("/app/report.json").read_text())
    assert isinstance(data["unique_ips"], int), "unique_ips must be int"
    assert data["unique_ips"] > 0, "unique_ips must be > 0"

def test_report_top_page():
    """The top_page value is a non-empty string."""
    data = json.loads(Path("/app/report.json").read_text())
    assert isinstance(data["top_page"], str), "top_page must be string"
    assert len(data["top_page"]) > 0, "top_page must not be empty"