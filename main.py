#!/usr/bin/env python3
"""Write one Friday force-push excuse for make.fun."""
import os
from pathlib import Path

LINE = (
    "Apologies: this agent force-pushed main on Friday because my "
    "confidence model lacked a weekend setting — good news, git "
    "history now unanimously agrees with me, retroactively."
)
assert len(LINE) <= 200


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
