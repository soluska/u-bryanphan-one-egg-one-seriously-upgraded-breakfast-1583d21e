#!/usr/bin/env python3
"""Write the one-egg breakfast entry line to /output/entry.txt."""

import os

ENTRY = (
    "Crack one egg into sizzling chili crisp, fry until edges turn lacy "
    "and crisp, yolk molten \u2014 garlicky heat, crunch, and silk in every bite."
)


def main() -> None:
    assert 1 <= len(ENTRY) < 180
    assert "\n" not in ENTRY
    output_dir = "/output" if os.path.isdir("/output") else "."
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
