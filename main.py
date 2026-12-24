"""Write the one-line late excuse that this entry submits for judging."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: the barista wrote 'Brian' on my cup, "
    "so I waited 11 minutes for Brian to claim my coffee."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line of 1-160 characters")
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    target = Path(raw.strip()) if raw.strip() else Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    tmp = target / "entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(target / "entry.txt")


if __name__ == "__main__":
    main()
