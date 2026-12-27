"""Write the half-asleep bargain with the alarm clock to entry.txt."""

# Entry length: 152 characters, within the 160-character limit.

import os
from pathlib import Path

ENTRY = (
    "Five more minutes - I swear on the 7:10 train, my 9:00 dentist "
    "and every resolution since 2023; wake me at 6:52 and I'll "
    "pretend getting up was my idea."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
