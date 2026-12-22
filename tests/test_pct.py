"""Unit tests for student percentage calculation (pct) with parametrization."""

from typing import Any

import gradebook
import pytest


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        pytest.param({}, "0", id="no-marks"),
        pytest.param({"A1": 15}, "7.5", id="quiz-15-of-20"),
        pytest.param({"A1": 20}, "10.0", id="quiz-full-marks"),
        pytest.param({"A1": 0}, "0.0", id="quiz-zero-score"),
        pytest.param({"A1": 15, "A2": 40}, "31.5", id="two-assessments"),
    ],
)
def test_percentage_for_scores(state: dict[str, Any], scores: dict[str, int], expected: str) -> None:
    """Test various score combinations produce the expected weighted percentage."""
    for assessment, score in scores.items():
        state["marks"].append({"student": "S1", "assessment": assessment, "score": score})
    result = gradebook.pct(state, "S1")
    assert result == expected


def test_mark_for_unknown_assessment_is_ignored(state: dict[str, Any]) -> None:
    """Marks tied to an unknown assessment ID should be ignored."""
    state["marks"].append({"student": "S1", "assessment": "GHOST", "score": 15})
    result = gradebook.pct(state, "S1")
    assert result == "0"


def test_pct_accepts_explicit_state(state: dict[str, Any]) -> None:
    assert gradebook.pct(state, "S1") == "0"