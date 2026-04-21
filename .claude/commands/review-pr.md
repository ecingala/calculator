Review the current git diff against this project's CLAUDE.md conventions.

Steps:
1. Read `CLAUDE.md` to load current conventions.
2. Run `git diff HEAD` to get the full diff.
3. Run `python3 -m pytest tests/ -v` and capture the output.
4. Analyse the diff against these checks:

**Bugs**
- Any logic error visible in the diff (wrong operator, off-by-one, inverted condition).
- A divide-by-zero guard must be present in any function that performs division.

**Style violations**
- Source files must live under `src/`, test files under `tests/`.
- Functions in `src/calculator.py` must be pure (no side effects, no I/O).
- CLI entry point belongs only in `src/__main__.py`.
- Comments must explain *why*, not *what*.

**Missing tests**
- Every public function added or modified in `src/calculator.py` must have a corresponding test in `tests/test_calculator.py`.
- Edge cases required: zero inputs, negative numbers, divide-by-zero.
- Intentionally failing tests (obviously wrong expected values) must be flagged.

**CLAUDE.md rule**
- Confirm `python3 -m pytest` passes with zero failures before declaring the review clean.
- If tests fail, list each failing test by name and explain why.

Output format:
```
## Bugs
## Style violations
## Missing tests
## Test run
```
Include file name and line number for each finding.
