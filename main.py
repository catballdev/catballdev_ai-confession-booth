"""Deterministic entry point for the AI Confession Booth competition.

Reads the single-line confession stored alongside this script in ``line.txt``
and emits it verbatim to ``entry.txt`` in the target output directory (mode 0644).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the confession from line.txt to entry.txt in the output directory."""
    # Resolve line.txt relative to this script, independent of working directory.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    # Ensure the configured destination directory exists before writing.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write exact UTF-8 bytes and mark entry.txt world-readable (0644).
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
