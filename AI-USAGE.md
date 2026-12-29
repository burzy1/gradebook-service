# AI Usage

## What AI generated
- Step-by-step instructions and Git commands for Task 1.
- Refactored `report.py` code suggestions and template files.

## What I checked
- Verified all baseline tests pass with `python -m pytest`.
- Confirmed `tests/test_report.py` was not modified.

## What I rejected and why
- (Fill in anything you changed or skipped, e.g., keeping starter code unmodified in Task 1 instead of refactoring early.)

## Lab 10
- **What AI generated:** Helper code snippets and step-by-step instructions for `result.py`, tests, Git commands, and `NOTES.md`.
- **What I checked:** Verified every test, Git branch/merge/rebase state, conflict resolution, `git bisect` result, and code review findings directly in the terminal.
- **What I rejected:** Kept commits small and one-change-per-commit, and avoided rebasing pushed commits.

## Lab 11
- **What AI generated:** Setup steps, `.gitignore`/`.gitattributes` rules, `pyproject.toml` packaging snippet, `lock.py` helper, and wheel-verification commands for reproducible builds.
- **What I checked:** Verified all 57 tests pass with `python -m pytest -q`, confirmed `.venv/`, `dist/`, and `build/` stay untracked, and checked `requirements.txt` line endings and pinned versions.
- **What I rejected:** Kept `tests/` and unrelated files out of `py-modules` in `pyproject.toml`, and avoided committing `.venv/` or build artifacts.

## Task 3: Locked versions
- **Four packages requested in `dev`:** `pytest`, `ruff`, `mypy`, `build`
- **Two packages in `requirements.txt` I did not ask for:** `pluggy`, `iniconfig` (you can also mention others like `colorama`, `pygments`, `packaging`, or `pyproject_hooks`)

## Lab 12
- **What AI generated:** GitHub Actions workflow YAML (`.github/workflows/ci.yml`), Git commands, and `NOTES.md` templates for CI, matrix testing, caching, and branch protection.
- **What I checked:** Ran `pytest`, `ruff`, and `mypy` locally before pushing, inspected GitHub Actions run logs/timings directly, and verified branch protection blocks failing PRs.
- **What I rejected:** (Fill in anything you changed or skipped.)