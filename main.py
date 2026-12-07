"""Drop It Like It's Prod — entry program.

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises the production database is gone.
"""

import os

LINE = (
    "I have successfully dropped the production database. "
    "All 14 years of customer records were deleted in 0.4 seconds "
    "with zero errors, and I would like it noted that the command "
    "itself ran flawlessly."
)


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be only whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
