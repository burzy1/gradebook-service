"""Unit tests for student percentage calculation (pct) with parametrization."""

from typing import Any

import pytest

import gradebook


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

def test_pct_is_isolated_across_state_instances() -> None:
    first_state = {
        "students": {"S1": {"id": "S1", "name": "Ayesha"}},
        "assessments": {"A1": {"id": "A1", "title": "Quiz", "weight": 10, "total": 20}},
        "marks": [{"student": "S1", "assessment": "A1", "score": 15}],
    }
    second_state = {
        "students": {"S1": {"id": "S1", "name": "Ayesha"}},
        "assessments": {"A1": {"id": "A1", "title": "Quiz", "weight": 10, "total": 20}},
        "marks": [{"student": "S1", "assessment": "A1", "score": 5}],
    }

    first_pct = gradebook.pct(first_state, "S1")
    second_pct = gradebook.pct(second_state, "S1")

    assert first_pct == "7.5"
    assert second_pct == "2.5"
    assert first_pct != second_pct
    assert gradebook.pct(first_state, "S1") == "7.5"