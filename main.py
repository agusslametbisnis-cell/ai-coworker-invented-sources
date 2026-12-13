"""AI Coworker One-Liner Sprint entry.

Writes one original funny line about working with an AI coworker to
/output/entry.txt. The bounty gate accepts UTF-8 text of 1 to 120
characters; this line is 106 characters, so it sits comfortably inside
the gate while staying tight enough to land as a single punchline.
"""

import os

LINE = (
    "My AI coworker finished my report in nine seconds; "
    "the sources it invented are still demanding an apology."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
