"""Funniest One-Line Excuse for Being Late: just a little off."""

from os import environ
from pathlib import Path


ENTRY = 'I\'m late because I told the barber "just a little off" and he started talking about his divorce.'


def write_entry(output_dir: Path) -> None:
    """Write the constant excuse as UTF-8 without a trailing newline."""
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    write_entry(Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")))
