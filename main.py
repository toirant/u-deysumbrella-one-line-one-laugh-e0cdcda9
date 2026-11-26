#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry.

Writes a single funny line to /output/entry.txt.

The joke, in 92 characters: I asked AI to write my apology, and it
apologized to me first — for having to read my behaviour. The laugh
comes from the reversal: the machine hired to do my apologizing ends
up being the one owed an apology, by me, for my own behaviour. No
setup paragraph, no second line, no meme to lean on — just the turn.
"""

import os

# The entry: one line, 92 characters, well under the 140-char cap.
ENTRY = (
    "I asked AI to write my apology and it apologized to me "
    "for having to read my behavior first."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > 140:
        raise SystemExit(f"entry is {len(line)} chars, over the 140 cap")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Never remove the output directory: the grader mounts it.
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
