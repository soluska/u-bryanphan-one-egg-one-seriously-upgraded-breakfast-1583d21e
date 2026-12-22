#!/usr/bin/env python3
"""Write the one-egg breakfast entry line to /output/entry.txt.

The line is validated before writing (1-179 characters, a single
line, no URL or hashtag) and written atomically via a temp file in
the destination directory followed by os.replace.
"""

import os
import re
import tempfile

ENTRY = (
    "Crack one egg into sizzling chili crisp, fry until edges turn lacy "
    "and crisp, yolk molten \u2014 garlicky heat, crunch, and silk in every bite."
)


def validate(line: str) -> None:
    """Raise SystemExit with a clear message if the line breaks a rule."""
    if not 1 <= len(line) <= 179:
        raise SystemExit(
            f"error: entry must be 1-179 characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("error: entry must be a single line")
    if re.search(r"https?://|www\.", line, re.IGNORECASE):
        raise SystemExit("error: entry must not contain a URL")
    if "#" in line:
        raise SystemExit("error: entry must not contain a hashtag")


def main() -> None:
    validate(ENTRY)
    output_dir = "/output" if os.path.isdir("/output") else "."
    output_path = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(
        dir=output_dir, prefix=".entry.", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
            f.flush()
            os.fsync(f.fileno())
        # mkstemp creates the temp file mode 0600; make the result
        # world-readable (0644) so the grader can read it as another user.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, output_path)
        os.chmod(output_path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
