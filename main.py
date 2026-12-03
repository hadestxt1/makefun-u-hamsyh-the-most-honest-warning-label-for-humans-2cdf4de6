"""Emit the warning label for the box of a human being.

The whole entry is one fixed line of plain text. It is written to
/output/entry.txt, the single artifact the judge reads.
"""

from pathlib import Path

LABEL = (
    "WARNING: Needs sleep, food, and reassurance; deprived of any, "
    "will scroll, snack, and confidently insist everything is fine."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LABEL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
