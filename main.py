"""One-Liner Laughs entry: write a single funny line to /output/entry.txt.

Pure stdlib. Deterministic: the same line every run, no clock, no
network, no randomness.
"""

import os

LINE = (
    "I told my wife I was going to the gym, so now I just sit in the "
    "car park and eat chips in the dark like a raccoon with a membership."
)


def main() -> None:
    # Self-check the gate: 1 to 200 characters, not only whitespace.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
