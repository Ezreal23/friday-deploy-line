#!/usr/bin/env python3
"""Write a one-line joke about deploying on a Friday."""

import os
from pathlib import Path

LINE = (
    "Deployed Friday at 4:59; by 5:03 I was incident commander "
    "and my weekend was the incident."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip()
    assert "Friday" in LINE and "deployed" in LINE.lower()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
