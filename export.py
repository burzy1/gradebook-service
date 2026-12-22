import json
from collections.abc import Callable
from typing import Any

Formatter = Callable[[list[dict[str, Any]]], str]


def to_csv(rows: list[dict[str, Any]]) -> str:
    lines = ["id,name,percentage"]
    for row in rows:
        lines.append(f"{row['id']},{row['name']},{row['percentage']}")
    return "\n".join(lines) + "\n"


def to_json(rows: list[dict[str, Any]]) -> str:
    return json.dumps(rows, indent=2) + "\n"


FORMATTERS: dict[str, Formatter] = {
    "csv": to_csv,
    "json": to_json,
}


def render(rows: list[dict[str, Any]], fmt: str) -> str:
    formatter = FORMATTERS.get(fmt)
    if formatter is None:
        raise ValueError(f"unknown format: {fmt}")
    return formatter(rows)


def export_report(rows: list[dict[str, Any]], fmt: str, path: str) -> None:
    text = render(rows, fmt)
    with open(path, "w", encoding="utf8") as f:
        f.write(text)

def test_text_export(tmp_path: Path) -> None:
    path = tmp_path / "report.txt"
    export_report(ROWS, "text", str(path))
    assert path.read_text(encoding="utf8") == (
        "S1 Ayesha 84.0\n"
        "S2 Bilal 40.0\n"
    )
def to_text(rows: list[dict[str, Any]]) -> str:
    return "\n".join(f"{row['id']} {row['name']} {row['percentage']}" for row in rows) + "\n"

FORMATTERS: dict[str, Formatter] = {
    "csv": to_csv,
    "json": to_json,
    "text": to_text,
}