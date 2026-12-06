#!/usr/bin/env python3
"""Entry for make.fun competition
u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.

Writes a single excuse line -- the excuse a developer blurts out the
instant the production database is gone -- to /output/entry.txt
(or $MAKEFUN_OUTPUT/entry.txt when that variable is set).

The blurt has three beats: the denial ("it wasn't me"), the blame
("the terminal autocompleted it"), and the pivot to self-preservation
("I do know how to update my resume") -- the panic of someone who
already knows how this meeting ends.

Gate limits (from RULES.txt): UTF-8 text, 1 to 140 characters,
not only white space.

SPDX-License-Identifier: MIT
"""

import os
import sys

ENTRY = (
    "It wasn't me \u2014 the terminal autocompleted it! And no, I don't "
    "know how to un-drop a table, but I do know how to update my "
    "r\u00e9sum\u00e9."
)

MAX_CHARS = 140


def validate_entry(text: str) -> None:
    """Fail loudly unless the text is a valid single-line excuse."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if not any(ch.isalnum() for ch in text):
        raise ValueError("entry must contain at least one letter or digit")
    if "terminal" not in text.lower():
        raise ValueError("entry must blame the terminal")


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts the file's characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back: the file must hold exactly the validated entry.
    with open(path, encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            print("error: written file differs from validated entry",
                  file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
