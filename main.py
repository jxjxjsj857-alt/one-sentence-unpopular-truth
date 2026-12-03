#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest one-line truth to /output/entry.txt.
The gate requires UTF-8 text of 1-200 characters, not only whitespace,
on a single line.
"""

import os

ENTRY = "Nobody is too busy, they just decided you are not worth the time."


def main() -> None:
    # Collapse every whitespace run to one space (and strip the ends), so
    # the entry is a clean single line even if the source string is edited
    # later with stray spaces or line breaks.
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
