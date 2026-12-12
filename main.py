"""Instant noodles' one-line Yelp review of a 2 a.m. customer.

Writes a single 180-character review to entry.txt inside $MAKEFUN_OUTPUT_DIR
(defaults to /output). The file holds one line and no trailing newline.
"""

import os
from pathlib import Path

REVIEW = (
    "★★☆☆☆ 2:14 a.m., third packet this week, eaten over the sink beside the unwashed mug. "
    "Two stars. Broth: fine. Date: sad. I'm the most stable thing in your life, and I'm dissolving."
)


def write_review(target: Path) -> None:
    if not REVIEW.strip():
        raise ValueError("review text is empty: refusing to write a blank entry")
    if "\n" in REVIEW:
        raise ValueError("review must be a single line")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(REVIEW, encoding="utf-8")


def main() -> None:
    write_review(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
