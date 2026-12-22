# Code Review: `ranking.py`

1. **`top_student` (Rule 1 & Rule 2):**
   - **Problem:** `highest` starts at `0.0` and uses `percentage > highest`, so if the highest score in the class is `0.0`, it returns `""` instead of that student's name. It also returns `""` on an empty `marks` dict instead of raising `ValueError`.
   - **Fix:** Check `if not marks: raise ValueError("marks cannot be empty")` first, and initialize `highest` using `float("-inf")` (or the first item).

2. **`class_average` (Rule 2):**
   - **Problem:** Dividing by `len(marks)` raises `ZeroDivisionError` when `marks` is empty instead of raising `ValueError`.
   - **Fix:** Check `if not marks: raise ValueError("marks cannot be empty")` before dividing.

3. **`honour_list` (Rule 3):**
   - **Problem:** Uses a mutable default argument `names: list[str] = []`. Calling `honour_list("Ayesha")` and then `honour_list("Bilal")` reuses the same list and returns `["Ayesha", "Bilal"]` instead of `["Bilal"]`.
   - **Fix:** Change signature to `names: list[str] | None = None` and set `if names is None: names = []`.

## `ruff check .` Check
- Run `ruff check ranking.py tests/test_ranking.py` and note here whether Ruff flagged the mutable default argument (`B006`) or any of the other issues.