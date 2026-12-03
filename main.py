#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

Writes one funny line of text to the entry output file.
The line is the whole entry: short enough to read in a breath,
with a twist that lands on its own.
"""

import os
import sys

ENTRY_TEXT = "I asked AI to write my dating profile; now two chatbots are engaged and I'm still single."


def resolve_output_path():
    """Decide where the entry text goes.

    ENTRY_OUT wins first: a file path, or a directory that will
    hold entry.txt. Then MAKEFUN_OUTPUT_DIR, then /output/entry.txt,
    and finally entry.txt in the current directory.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(("/", os.sep)):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")

    return os.path.join(os.getcwd(), "entry.txt")


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
