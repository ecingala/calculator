# Skill: review-pr

Review the current git diff against this project's CLAUDE.md conventions.

## Steps

1. Read `CLAUDE.md` to load the current conventions.
2. Run `git diff HEAD` (or `git diff main...HEAD` if on a feature branch) to get the full diff.
3. Also run `python3 -m pytest tests/ -v` and capture the output.
4. Analyse the diff against each of the following checks:

### Bugs
- Any logic error visible in the diff (wrong operator, off-by-one, inverted condition, etc.).
- A divide-by-zero guard must be present in any function that performs division.

### Style violations
- All source files live under `src/`; all test files live under `tests/`.
- Functions in `src/calculator.py` must be pure (no side effects, no I/O).
- CLI entry point belongs only in `src/__main__.py`.
- No inline comments that describe *what* the code does — only *why* (non-obvious intent).
- Python 3.9+ syntax only.

### Missing tests
- Every public function added or modified in `src/calculator.py` must have a corresponding test in `tests/test_calculator.py`.
- Edge cases that must be covered: zero inputs, negative numbers, divide-by-zero.
- Intentionally failing tests (asserts with obviously wrong expected values) must be flagged and removed before merging.

### CLAUDE.md rule: run tests before done
- Confirm `python3 -m pytest` passes (zero failures) before declaring the review clean.
- If tests fail, list each failing test by name and explain why it fails.

## Output format

Report findings under three headings:

```
## Bugs
<list, or "None found">

## Style violations
<list, or "None found">

## Missing tests
<list, or "None found">

## Test run
<pass/fail summary from pytest -v output>
```

Be specific: include the file name, line number (from the diff), and a one-sentence explanation for each finding. If everything is clean, say so.
