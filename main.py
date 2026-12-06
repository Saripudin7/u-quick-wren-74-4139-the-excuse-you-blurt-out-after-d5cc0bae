"""Entry for make.fun competition u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.

Writes a single excuse line -- the excuse a developer blurts out the
instant the production database is gone -- to /output/entry.txt
(or $MAKEFUN_OUTPUT/entry.txt when that variable is set).

Gate limits (from RULES.txt): UTF-8 text, 1 to 140 characters,
not only white space.
"""

import os
import sys

ENTRY = (
    "It wasn't me, the terminal autocompleted it, and before you ask, "
    "no, I don't know how to un-drop a table."
)

MAX_CHARS = 140


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not any(ch.isalnum() for ch in text):
        print("error: entry must contain at least one letter or digit",
              file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
