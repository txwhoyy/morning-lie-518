#!/usr/bin/env python3
"""Write the one-sentence entry to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = (
    "One sock on, kettle screaming, I tell myself I'll answer that message "
    "at lunch and be in bed by ten, like either has ever happened on a Tuesday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
