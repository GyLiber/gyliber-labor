# GyLiber Labor

GyLiber Labor is a local TUI-based externalization workflow tool.

Its purpose is to present one currently required atomic output at a time and
allow the user to externalize that output before moving to the next one.

## Daily use (v1.1.0)\n\nFrom the repository directory run `gyliber today` for a **read-only** next-output briefing. It reports overdue records rather than silently treating them as today's work; choose/prepare real current mathematical outputs before acting. `gyliber` starts the focused terminal view. No external services, automatic imports, or notifications are required. `D` records a completion **only after** you independently produce and check an external artifact.\n\nThe completed archive now satisfies dependencies after a restart. Preparation rejects dependency cycles; activation fails without overwriting any active record when an ID conflicts. Files in `data/active/` are not automatically discarded or reset. This remains a local, manually prepared tool; it does not synchronize with Command Center and does not verify mathematical correctness.\n\n## Operating the Workflow

### Prepare Work

Create a decomposition JSON file containing the atomic outputs required for an upcoming work period.

Prepare it with:

```bash
gyliber prepare decomposition/<file>.json
```
Prepared outputs are stored in data/prepared/.

### Activate Work

Before beginning the work period:

```bash
gyliber activate
```

This moves prepared outputs into data/active/.

### Generate Outputs

Start the workflow:

```bash
gyliber
```

The TUI presents one output at a time.

- `N` — move to the next output.
- `D` — mark the current output externally completed and immediately display the next output.
- `Q` — exit without completing the current output.

Completed outputs are permanently retained in:

```
data/completed/
```

### Atomic Output Rule

An output should represent the smallest externally valid unit of progress.

For mathematics, this is one correct line in the formal versioned LaTeX work.

For computer science, this is one correct working code change captured by a commit.

Preparation outputs may represent a prerequisite definition, programming construct, algorithm, or other necessary component required before a direct output can be produced.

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

Version 1.1.0 — daily orientation and safe execution; previously 1.0.0.

## AI-assisted development

This project was developed with substantial assistance from OpenAI's ChatGPT,
including design decisions, documentation, implementation, testing, and
development guidance. Human review and execution remain part of the development
process.