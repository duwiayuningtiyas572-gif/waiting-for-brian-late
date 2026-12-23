"""Write the one-line late excuse that this entry submits for judging."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: the barista wrote 'Brian' on my cup, "
    "so I waited 11 minutes for Brian to claim my coffee."
)


def main() -> None:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    target = Path(raw.strip()) if raw.strip() else Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
