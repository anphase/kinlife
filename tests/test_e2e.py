"""End-to-end tests: run the real command in a child process, as a user would."""

import subprocess
import sys
from pathlib import Path

SEEDS = Path(__file__).resolve().parent.parent / "seeds"


def run_kinlife(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "kinlife", *args],
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
        timeout=60,
        check=False,
    )


def test_bundled_glider_moves_one_cell_diagonally_in_four_generations() -> None:
    result = run_kinlife("--plain", "-n", "4", "-p", "0", str(SEEDS / "glider.txt"))
    assert result.returncode == 0, result.stderr
    assert result.stdout.count("Generation") == 5
    assert "Generation 4  X=5" in result.stdout


def test_every_bundled_seed_runs_under_every_rule() -> None:
    for seed in sorted(SEEDS.glob("*.txt")):
        for rule in ("life", "highlife", "daynight", "brain"):
            result = run_kinlife(
                "--plain", "-n", "3", "--rule", rule, "--rng-seed", "1", str(seed)
            )
            assert result.returncode == 0, (seed.name, rule, result.stderr)
            assert "Generation 3" in result.stdout


def test_same_rng_seed_gives_identical_output() -> None:
    args = ("--plain", "-n", "20", "--rng-seed", "7")
    seed = str(SEEDS / "competing-populations.txt")
    assert run_kinlife(*args, seed).stdout == run_kinlife(*args, seed).stdout


def test_missing_seed_file_fails_with_a_message_and_no_traceback() -> None:
    result = run_kinlife("--plain", "-n", "1", "no-such-seed.txt")
    assert result.returncode != 0
    assert result.stderr.strip()
    assert "Traceback" not in result.stderr
