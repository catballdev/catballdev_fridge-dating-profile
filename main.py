"""Deterministic runner that writes the fridge dating-profile entry to entry.txt."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when non-empty, or default to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt next to this script and copy it verbatim to entry.txt."""
    # Anchor line.txt next to main.py so callers in any working directory succeed.
    line_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Preserve exact UTF-8 bytes and enforce world-readable 0644 permissions.
    output_path.write_bytes(line_path.read_bytes())
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
