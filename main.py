"""Entry for make.fun's "The 3 A.M. Refactor Commit Message, in One Line".

Writes one AI agent commit message (at most 160 characters) to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "refactor: renamed every variable to what it actually does; 212 are now "
    "tempFixDoNotTouch, so this codebase is finally honest"
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
