# Verification

Run `sh scripts/ci-local.sh` (see `AGENTS.md`). It covers the engine, the CLI and the plain
renderer, including end-to-end runs of the real command in `tests/test_e2e.py`.

There is no server, sign-in or user data, so there are no test accounts; fixtures are the
bundled `seeds/` files and `--rng-seed` makes runs reproducible.

## Only a person can check

- **The full-screen curses UI** (colours, resize, key handling in a real terminal). Why: it
  needs a real TTY; tests cover the session logic and the plain fallback, not the drawing.
  Run `kinlife seeds/gosper-gun.txt` and try `space`, `s`, `+`, `-`, `r`, `w`, `q`.
- **Colour legibility and terminal compatibility** across terminal emulators. Why: it is a
  judgement about appearance on hardware and themes we do not have.
- **Publishing to PyPI**. Why: it needs the owner's PyPI token.
