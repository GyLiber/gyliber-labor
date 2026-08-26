# GyLiber Labor

GyLiber Labor is a local TUI-based externalization workflow tool.

Its purpose is to present one currently required atomic output at a time and
allow the user to externalize that output before moving to the next one.

## Requirements

- Python 3.10+

## Development setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Run

```bash
gyliber
```

## Test

```bash
pytest -q
```

## Project status

Version 0.1.0 — initial development.

## AI-assisted development

This project was developed with substantial assistance from OpenAI's ChatGPT,
including design decisions, documentation, implementation, testing, and
development guidance. Human review and execution remain part of the development
process.