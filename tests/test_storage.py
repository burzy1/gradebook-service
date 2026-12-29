"""Unit tests for gradebook file storage (load/save)."""

import json
from pathlib import Path

import pytest

import gradebook


@pytest.fixture
def data_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Provide a temporary gradebook.json file path."""
    path = tmp_path / "gradebook.json"
    monkeypatch.setattr(gradebook, "DATA", str(path))
    return path


def test_saved_gradebook_loads_back_unchanged(data_file: Path, state: dict, monkeypatch: pytest.MonkeyPatch) -> None:
    """Saving and loading state should preserve data accurately."""
    monkeypatch.setattr(gradebook, "STATE", state)
    gradebook.save()
    monkeypatch.setattr(gradebook, "STATE", {})
    gradebook.load()
    assert gradebook.STATE == state


def test_missing_file_gives_an_empty_gradebook(data_file: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Loading when the data file is missing initializes an empty state."""
    monkeypatch.setattr(gradebook, "STATE", {})
    gradebook.load()
    assert gradebook.STATE == {"students": {}, "assessments": {}, "marks": []}


def test_corrupt_file_stops_loading_with_a_json_error(data_file: Path) -> None:
    """Loading a malformed JSON file should raise a JSONDecodeError."""
    data_file.write_text("{bad", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        gradebook.load()