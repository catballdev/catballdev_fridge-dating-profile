"""Deterministic emitter for the 'Your Fridge Writes Your Dating Profile' entry.

Reads `line.txt` beside this script and writes it unchanged to `entry.txt`
inside the configured output directory.
"""

import os
from pathlib import Path


def _resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when non-empty, otherwise fall back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt next to this script and write it verbatim to entry.txt."""
    # Anchor line.txt to this script's directory so any caller cwd works.
    script_dir = Path(__file__).resolve().parent
    line_bytes = (script_dir / "line.txt").read_bytes()

    # Ensure the destination directory exists before writing entry.txt.
    output_dir = _resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact bytes deterministically and ensure world-readable permissions.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(line_bytes)
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
