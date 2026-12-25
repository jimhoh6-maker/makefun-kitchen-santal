"""Kitchen Santal 33 — write the one-line entry to ``entry.txt``.

Kitchen perfumery, one line at a time: a warmed cedar chopstick, spices,
and a drop of olive oil standing in for a designer fragrance. The entry
is stored in :data:`LINE` and checked by :func:`_validate` — a single
line, non-empty, within the generous 1000-character limit — before
:func:`main` writes it anywhere.

The file is written to ``/output/entry.txt`` where the bounty runner
expects it, falling back to ``./output/entry.txt`` for local runs.
:func:`main` returns ``0`` on success and ``1`` on a validation failure.
"""

import sys
from pathlib import Path

LINE = "Warm a cedar chopstick, rub it with cardamom, nutmeg and a drop of olive oil, then wave it around like Santal 33 moved into your kitchen."
MAX_CHARS = 1000
ENTRY_FILENAME = "entry.txt"


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit.

    Even with a 1000-character budget the single-line rule matters, and
    reporting the measured length keeps future edits honest.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
