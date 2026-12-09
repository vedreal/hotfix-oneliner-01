#!/usr/bin/env python3
"""Write the sharpest one-line commit message for a Friday 5 PM hotfix.

Entry for make.fun competition
u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.

The line was chosen by scoring 10 candidates against every criterion in
the kit judge rubric (see CANDIDATES.md). The winner names what broke
(the Friday deploy) and that it is fixed (reverted, prod is back) in
seven words, and its wit is the situation itself: a Friday deploy.
"""

import os

# The winning line: 42 characters, inside the 1-100 char gate.
LINE = "hotfix: revert Friday deploy, prod is back"


def main() -> None:
    # Validate the gate before writing anything: the sealed scorer only
    # accepts UTF-8 text of 1 to 100 characters, not only whitespace.
    # The line is a fixed constant, so this is a belt-and-braces check
    # that fails loudly here instead of silently at grading time.
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 100:
        raise ValueError(f"entry must be at most 100 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is exactly the line, byte for byte.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
