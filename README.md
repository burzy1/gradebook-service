# Gradebook Service

Python HTTP gradebook service with student records, assessments, JSON persistence, input validation and automated tests.

![Language](https://img.shields.io/badge/Project-Python-2563eb) ![Scope](https://img.shields.io/badge/Scope-Academic%20project-64748b)

## Features

- Record students, assessments and marks.
- calculate percentages.
- persist state in JSON.
- return structured HTTP errors..

## Architecture

```mermaid
flowchart TD
    Client --> Handler[HTTP handler] --> Models[Validation and domain functions] --> State[In-memory state] --> JSON[gradebook.json]
```

`gradebook.py` handles HTTP routing, storage and reporting; `models.py` validates input; `errors.py` defines domain errors; `tests/` contains pytest tests.

## Getting started

Clone the repository and open its root in a terminal. Windows commands below assume Python, Node.js or a GCC C++ compiler is available as appropriate.

```powershell
git clone https://github.com/burzy1/gradebook-service.git
cd gradebook-service
python gradebook.py 8000
```

Use fictional records on a trusted local network; the server has no authentication.

## API overview

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Health response |
| GET | `/students` | List students |
| GET | `/students/{id}` | Student details |
| GET | `/assessments` | List assessments |
| GET | `/report` | Grade report |
| POST | `/students` | Create student |
| POST | `/assessments` | Create assessment |
| POST | `/marks` | Submit mark (review current handler) |

## Verification

**Source snapshot result:** 20 tests passed in an isolated source copy.

To reproduce the relevant check (run from the appropriate source directory):

```text
python -m pip install pytest
python -m pytest -q
```

## Limitations and future improvements

No authentication or database server. Binds to all interfaces; use only on a trusted local network. The student detail percentage and weighted report calculation differ; review grading rules before reuse. The later `add_mark` definition shadows an earlier definition; HTTP mark submission needs explicit regression testing.

## Author

[Burhan Ahmad](https://github.com/burzy1) — Software Engineering student.

## License

No new license is granted by this documentation. Check the repository for existing licensing terms before redistribution.

<!-- verified-visuals -->
## Application preview

![Application preview](docs/execution.png)

Actual execution output rendered as a terminal-style image. See [raw output](docs/run-output.txt) for the full transcript.

<!-- project-insights:begin -->
## Project Insights

![Repository analytics: language distribution and weekly commits](docs/project-insights/dashboard.svg)

Statistics are refreshed weekly using GitHub repository data and default-branch commit history. Language percentages are based on GitHub-reported bytes; activity includes documentation changes and excludes automated analytics refresh commits. These are activity metrics, not code coverage or production-readiness scores.

[View repository activity](https://github.com/burzy1/gradebook-service/graphs/commit-activity) | [Refresh workflow](https://github.com/burzy1/gradebook-service/actions/workflows/project-insights.yml)
<!-- project-insights:end -->

<!-- engineering-quality:begin -->
## Engineering Quality

[![Engineering Quality](https://github.com/burzy1/gradebook-service/actions/workflows/engineering-quality.yml/badge.svg?branch=main)](https://github.com/burzy1/gradebook-service/actions/workflows/engineering-quality.yml)

Pytest and measured XML coverage; Ruff and installed dependency audit are advisory. Coverage includes files discovered by coverage.py; no minimum threshold is enforced. See [quality checks and limitations](docs/QUALITY.md). A green badge indicates the required CI checks passed, not production readiness.
<!-- engineering-quality:end -->
