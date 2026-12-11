# Agent notes

Kinlife is a local Python CLI and terminal UI: no server, no browser, no sign-in and no
stored data, so there are no test accounts to seed. Its fixtures are the files in `seeds/`.

## The one headless command

```
sh scripts/ci-local.sh
```

It lints, type-checks, runs every test (including the process-level end-to-end tests in
`tests/test_e2e.py`, which run the real `python -m kinlife` in a child process against the
bundled seeds) and enforces the coverage and complexity ratchet. It needs the dev extras:
`python3 -m venv .venv && .venv/bin/pip install -e '.[dev]'`. Exit 0 means pass.

To see a change running, use the `verify` skill (`.claude/skills/verify/SKILL.md`). What only
a person can check is listed in `docs/verification.md`.
