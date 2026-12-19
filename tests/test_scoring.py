import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.services.scoring import (
    calculate_resume_strength,
    scan_action_verbs,
    scan_quantifiable_metrics,
)


def test_action_verbs_capped():
    score, found = scan_action_verbs("developed built designed optimized led created")
    assert found
    assert score <= 20


def test_quantifiable_metrics_found():
    score, matches = scan_quantifiable_metrics("Improved speed by 30% for 500 users")
    assert matches
    assert score > 0


def test_resume_strength_sections():
    text = (
        "Experience Projects Education Technical Skills "
        "github.com/aaushx linkedin.com/in/ayush ayush@example.com 987-654-3210"
    )
    score, breakdown = calculate_resume_strength(text.lower(), text)
    assert score == 100
    assert breakdown["contact_info"]["github"] is True


def test_resume_strength_empty():
    score, breakdown = calculate_resume_strength("", "")
    assert score == 0
    assert breakdown["projects"]["checked"] is False
