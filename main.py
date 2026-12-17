#!/usr/bin/env python3
"""Late Work Excuse: one-line bounty entry.

Prints the exact entry and writes it to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, or ``/output`` by default).
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late - my alarm and I are in couples therapy, and honestly, it's not going well."


def main() -> None:
    """Print the entry and save it for the grader."""
    assert "\n" not in ENTRY  # the bounty asks for exactly one line
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Local run without a writable /output: keep the entry beside us.
        Path(__file__).with_name("entry.txt").write_text(
            ENTRY + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
