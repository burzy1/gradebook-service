# Task 2 & Task 8: Failure Investigation Notes

## 1. Initial Test Requests Results (Task 2)

- **(a) GET /students/NOPE**
  - **Status:** `200 OK`
  - **Response:** `{"error": "not found"}`

- **(b) POST /students with body "5"**
  - **Status:** Server crashed (`Empty reply from server`).

- **(c) Invalid mark score "abc"**
  - **Status:** `200 OK`
  - **Response:** Accepted string score `"abc"` without validation.

- **(d) Assessment with total "0"**
  - **Status:** `200 OK`
  - **Response:** Created assessment with total "0".

- **(e) POST mark for non-existent assessment**
  - **Status:** `200 OK`
  - **Response:** Created mark for non-existent assessment.

---

## 2. Why deleting gradebook.json was necessary

Deleting `gradebook.json` between tests cleared saved corrupted data from previous tests so that it did not interfere with subsequent test cases.

---

## 3. Bare `except:` Clauses Found (Task 2)

- **Line 19:** In `load()` catching all exceptions during file loading.
- **Line 28:** In `save()` catching all exceptions and passing silently.
- **Line 84:** In POST body parsing catching all JSON decoding errors.

---

## 4. Post-Fix Test Request Results (Task 8)

- **(a) GET /students/NOPE**
  - **Status:** `404 Not Found`
  - **Response:** `{"error": "Student 'NOPE' not found."}`

- **(b) POST /students with body 5**
  - **Status:** `400 Bad Request`
  - **Response:** `{"error": "Payload must be a JSON object."}`

- **(c) POST mark with score "abc"**
  - **Status:** `400 Bad Request`
  - **Response:** `{"error": "Field 'score' must be a valid number."}`

- **(d) POST assessment with total "0"**
  - **Status:** `400 Bad Request`
  - **Response:** `{"error": "Assessment total must be greater than 0."}`

- **(e) POST mark for non-existent assessment**
  - **Status:** `404 Not Found`
  - **Response:** `{"error": "Assessment 'A1' does not exist."}`
// ============================================================== (LAB 04)
# Lab 04 - Proving the tests can fail
I changed the / to * in pct() and ran the tests:
3 failed, 25 passed

After undoing the change:
28 passed

## Which double is which
- Stub: fixed_now in tests/test_add_mark.py. It always returns the same time,
  so the expected "at" value is known.
- Fake: the state fixture in tests/conftest.py. It is a plain dict that works
  like the real gradebook. The files in tests/test_storage.py are real files
  in tmp_path.
- Mock: Mock() passed as save in tests/test_add_mark.py. It records the call,
  so the tests can check "called once" and "not called".

## Why I did not mock pct() or the file in Task 5
- pct() is plain logic inside my own program. I can call it directly, and
  mocking it would hide the very calculation under test.
- tmp_path gives a real, empty file for each test. Testing load() and save()
  against it checks what really happens (JSON written and read back, a
  missing file, a corrupt file). A mock would only check that I called open.

## LAB 05 TASK 01 
# Lab 05 Notes

## Task 1
- Total coverage: 25%
- Lowest coverage file: src/orders.py (16%)

## Task 2
- Cycle 1 failure message: ...
- Cycle 2 failure message: ...
- Cycle 4 failure message: ...
- Did cycle 3 fail first? No


## Debug A ===============================================
[6b105bb5a5f3f2248fd06fca505f451de57832c8] Complete Task 1: Setup coverage, hypothesis, requirements, and NOTES.md
running 'python' 'check_trailing_slash.py'
127.0.0.1 - - [24/Nov/2026 14:03:50] "GET /students/S1/ HTTP/1.1" 404 -
GET /students/S1/ -> 404
Bisecting: 0 revisions left to test after this (roughly 1 step)
[ba5740ab2fd0be0a08a05a0e8e0c40b1eadf35b6] Complete Task 1: Setup coverage, hypothesis, requirements, and NOTES.md
running 'python' 'check_trailing_slash.py'
127.0.0.1 - - [24/Nov/2026 14:03:50] "GET /students/S1/ HTTP/1.1" 404 -
GET /students/S1/ -> 404
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[891061f425afcdf26a9167b96c3a88aebb3fd6cb] Add tests and clean up duplicate project
running 'python' 'check_trailing_slash.py'
127.0.0.1 - - [24/Nov/2026 14:03:51] "GET /students/S1/ HTTP/1.1" 404 -
GET /students/S1/ -> 404
891061f425afcdf26a9167b96c3a88aebb3fd6cb is the first 'bad' commit
commit 891061f425afcdf26a9167b96c3a88aebb3fd6cb
Author: Burhan Ahmad <burhanahmadcase@gmail.com>
Date:   Mon Sep 28 08:31:10 2026 +0500

    Add tests and clean up duplicate project

 software-construction-lab/README.md                  |   0
 software-construction-lab/requirements.txt           | Bin 468 -> 0 bytes
 .../src/__pycache__/hello.cpython-314.pyc            | Bin 496 -> 0 bytes
 software-construction-lab/src/hello.py               |   2 --
 .../test_hello.cpython-314-pytest-9.1.1.pyc          | Bin 1415 -> 0 bytes
 software-construction-lab/tests/test_hello.py        |   5 -----
 src/__pycache__/hello.cpython-314.pyc                | Bin 496 -> 496 bytes
 src/__pycache__/orders.cpython-314.pyc               | Bin 0 -> 2350 bytes
 .../test_hello.cpython-314-pytest-9.1.1.pyc          | Bin 1415 -> 1415 bytes
 .../test_orders.cpython-314-pytest-9.1.1.pyc         | Bin 0 -> 1965 bytes
 tests/test_orders.py                                 |  19 +++++++++++++++++++
 11 files changed, 19 insertions(+), 7 deletions(-)
 delete mode 100644 software-construction-lab/README.md
 delete mode 100644 software-construction-lab/requirements.txt
 delete mode 100644 software-construction-lab/src/__pycache__/hello.cpython-314.pyc
 delete mode 100644 software-construction-lab/src/hello.py
 delete mode 100644 software-construction-lab/tests/__pycache__/test_hello.cpython-314-pytest-9.1.1.pyc
 delete mode 100644 software-construction-lab/tests/test_hello.py
 create mode 100644 src/__pycache__/orders.cpython-314.pyc
 create mode 100644 tests/__pycache__/test_orders.cpython-314-pytest-9.1.1.pyc
 create mode 100644 tests/test_orders.py
bisect found first 'bad' commit

# Lab 06 Notes

| Bug | Cause | Fix | Test |
| :--- | :--- | :--- | :--- |
| Bug A | `self.path.removeprefix("/students/")` kept trailing `/` and query strings | Strip query string with `.split("?", 1)[0]` and `.strip("/")` before extracting `sid` | `test_student_is_found_with_a_trailing_slash_or_query` |
| Bug B | `add_assessment` mutated `state["assessments"]` before `save()` without rollback on `OSError` | Wrapped `save()` in `try...except` to delete the added assessment, log `log.warning(...)`, and re-raise | `test_failed_save_leaves_no_trace` |
| Bug C | `UnicodeDecodeError: 'utf-8' codec can't decode byte 0x80 in position 0: invalid start byte` | Decode body inside `try...except ValueError` in `_parse_json_body` to raise `ValidationError` (HTTP 400) | `test_body_that_is_not_utf8_is_a_bad_request` |

# Code Smells in `report.py`

| Smell | Where | Refactoring |
| :--- | :--- | :--- |
| Unclear names | `build_report`: `r`, `t`, `g`, `m`, `sum_all`, `avg`, `ag`, `text` | Rename Variable |
| Long function | `build_report` handles weighting marks, assigning letter grades, formatting lines, and calculating the class average | Extract Function |
| Duplicate code | `build_report` has two identical `if/elif/else` chains converting a numeric score to a letter grade (once for each student, once for the class average) | Extract Function |
| Magic numbers | `build_report`: bare grade thresholds `85`, `70`, `50` appear in both `if/elif` chains | Named Constant |

## Lab 08 — `pct()` Dependency Table

## Lab 08 — Task 5 Summary

- **Observed `GET /report` response:** `200 OK` with JSON rows in insertion order: `S2` (Bilal, `"75.0"`) followed by `S1` (Ayesha, `"0"`).
- **Callers changed:** Updated `pct(state, sid)` and `Handler._get` in `gradebook.py`, switched `tests/test_pct.py` from `loaded` to `state`, removed `patch.object` in `tests/test_properties.py` to pass local `state` directly, and updated `tests/test_weak.py` to pass `STATE` explicitly.
- **Behaviour to address separately:** Keep the existing `pct()` calculation and `GET /report` output unchanged for this lab; address the percentage formula discrepancy (`"75.0"` vs weighted `"7.5"`) in a separate change.

Note: `report.py` (from Lab 07) is outside today's task.

| Caller | Hidden dependency | Change needed |
| :--- | :--- | :--- |
| `gradebook.py` — `Handler._get` (student detail route, `s["percentage"] = pct(sid)`) | `gradebook.STATE` | Update to `pct(STATE, sid)` |
| `gradebook.py` — `Handler._get` (`/report` route, `{"id": sid, "name": s["name"], "pct": pct(sid)}`) | `gradebook.STATE` | Update to `pct(STATE, sid)` |
| `tests/test_pct.py` — percentage tests using `loaded` fixture | `gradebook.STATE` (patched by `loaded`) | Switch fixture from `loaded` to `state` and call `pct(state, sid)` |
| `tests/test_properties.py` — property test using `patch.object` on `gradebook.STATE` | `gradebook.STATE` (patched with `patch.object`) | Remove `patch.object` and pass local `state` directly: `pct(state, sid)` |

## Lab 09 — Task 2: `export_report` Responsibilities
1. Format rows as CSV text.
2. Format rows as JSON text.
3. Select the format / reject unknown formats with `ValueError`.
4. Write the rendered text to a file on disk.

## Lab 09 — Task 6: SOLID Summary & Design Restraint
- **Task 2 (Single Responsibility):** Separated CSV/JSON formatting (`to_csv`, `to_json`) from format selection and file writing.
- **Task 3 (Open/Closed):** Replaced the `if/elif` branch with the `FORMATTERS` registry and `render()` lookup.
- **Task 4 (Open/Closed in practice):** Added `to_text` and registered `"text"` with insertions only in `export.py`.
- **Task 5 (Dependency Inversion):** Extracted `write_file` and injected `write` into `export_report` so tests can use a fake writer.
- **Why no `Formatter` ABC with per-format subclasses:** Python functions and a dictionary registry already cover this with less boilerplate; an abstract base class with one subclass per format would be over-engineering.

# Lab 10 notes

## Lab 10 — Task 4: `git bisect` Result
- First bad commit: `5451e4ca2cd1f62f32ec5bbfb3b85bc13b841408` — `Tidy can_sit_exam`

## Lab 10 — Task 6: Summary Questions
- **(a) Merge vs. Rebase:** A merge keeps both branch histories and joins them with a new merge commit. A rebase replays one branch's commits on top of another branch, rewriting their hashes into a single straight-line history.
- **(b) Why not rebase pushed commits:** Rebasing creates new commits with new hashes, rewriting history. If others already pulled those commits, their history diverges from yours and causes confusing conflicts or duplicate commits.
- **(c) Why the given `ranking.py` test passed despite the bugs:** `test_normal_class` only tested a happy path (a non-empty class with positive scores and a single call to `honour_list`). It never tested a `0.0` top score, an empty dictionary, or calling `honour_list` a second time.


After restoring `requirements.txt` and reinstalling from it, `git diff requirements.txt` printed nothing again.

# Lab 11 notes

## Task 1: Start and see the problem
- **Python version:** `Python 3.14.7` (check with `python --version`)
- **pytest version:** `9.1.1` (from `python -m pip list`)
- **Why a classmate could get a different version next month:** Unpinned installs (`pip install pytest`) resolve against the latest PyPI release at install time, so new minor/patch versions or transitive dependency updates can change what gets installed.

## Task 3: Locked versions
- **Requested in `dev`:** `pytest`, `ruff`, `mypy`, `build`
- **Additional packages in `requirements.txt`:** `pluggy`, `iniconfig` (plus transitive packages like `colorama`, `Pygments`, `packaging`, `pyproject_hooks`)

## Task 5: Build a wheel
- **Inside the wheel (`dist\gradebook_service-0.1.0-py3-none-any.whl`):** *(paste `python -m zipfile -l dist\gradebook_service-0.1.0-py3-none-any.whl` output here)*
- **Not inside the wheel:** `tests/`, `NOTES.md`, `AI-USAGE.md`, `README.md`, `lock.py`, `.venv/`, `dist/`, `build/`

## Task 6: Setup steps and finish
- **(a) Range vs. pin:** Use ranges (e.g., `pytest>=8`) in `pyproject.toml` to state compatible requirements; use pins (e.g., `pytest==9.1.1`) in `requirements.txt` for reproducible lockfile builds.
- **(b) Why commit `requirements.txt` but not `.venv`:** `requirements.txt` is small, readable text that records exact versions for `git diff` review, whereas `.venv` is OS-specific, large, and regenerable.
- **(c) Why test setup steps on a fresh copy:** It catches missing files, wrong paths, hidden assumptions from your local machine, or undeclared dependencies before anyone else tries to run the project.

# Lab 12 notes

## Task 1: First workflow
- **Run name:** `Lab 12 Task 1: add initial GitHub Actions CI workflow` (CI #1)
- **Duration:** `27s`

## Task 3: A red build
- **Failed step:** `ruff check .`
- **Error line:** *(paste the exact error line from GitHub Actions here)*
- **Earlier steps that passed:** `actions/checkout@v4`, `actions/setup-python@v5`, `pip install -r requirements.txt`, `pip install -e . --no-deps`, `python -m pytest`
- **Why the job is red anyway:** A CI job runs steps in order and stops at the first failing step; because `ruff check .` is a required quality gate, its failure marks the entire job red even though the tests passed.

## Task 3: Error
F401 [*] `os` imported but unused
 --> result.py:1:8
  |
1 | import os
  |        ^^
2 |
3 | PASS_MARK = 50
  |
help: Remove unused import: `os`
  |
  - import os
1 |
  |

Found 1 error.
[*] 1 fixable with the `--fix` option.

## Task 6: Protect main
- **(a) Quality gate:** An automated check (such as `pytest`, `ruff`, or `mypy`) that must pass before code is allowed to merge.
- **(b) What a matrix catches:** Version-specific deprecations, stdlib/typing differences, dependency wheel availability, or subtle behavior changes across Python 3.11, 3.12, and 3.13 that a single version misses.
- **(c) Why protect `main`:** It prevents broken or unreviewed commits from landing on the default branch and enforces that every change passes CI via pull request.