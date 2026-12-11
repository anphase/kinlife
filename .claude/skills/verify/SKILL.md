---
name: verify
description: Run kinlife from this checkout and drive it to the code you changed (CLI, no server or browser).
---

1. Set up once: `python3 -m venv .venv && .venv/bin/pip install -e '.[dev]'`.
2. Run the gate: `sh scripts/ci-local.sh` (includes the process-level tests in `tests/test_e2e.py`).
3. Drive the change by hand with the real command, plain output so it works without a TTY:
   `.venv/bin/kinlife --plain -n 5 --rng-seed 1 [--rule life|highlife|daynight|brain] seeds/glider.txt`.
   Probe around it: a missing seed file, an invalid option, `--wrap`, a different rule.
4. Report PASS, FAIL or BLOCKED with the command output as evidence.

Not checkable headlessly (needs a person at a real terminal): the curses UI. See
`docs/verification.md`.
