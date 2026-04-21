# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

"Run `npm test` before claiming any task is done" and "Never commit without asking first."

## Commands

```bash
# Install dev dependencies
pip3 install pytest

# Run all tests
python3 -m pytest

# Run a single test file
python3 -m pytest tests/test_calculator.py

# Run the CLI
python3 -m src <operation> <a> <b>
# Operations: add, subtract, multiply, divide
# Example: python3 -m src add 3 5
```

## Architecture

`src/calculator.py` — pure arithmetic functions (`add`, `subtract`, `multiply`, `divide`).  
`src/__main__.py` — argparse CLI that wraps the calculator functions; run via `python3 -m src`.  
`tests/test_calculator.py` — pytest tests for all operations including edge cases.
