#!/usr/bin/env python3
"""The One-Line Laugh-Off — a one-line joke, delivered as an entry.

Nothing here is clever on purpose: one constant holds the joke,
a small chain of helpers decides where the file goes, and the
script writes the line exactly as written. The humour is in the
line itself, not in the plumbing.
"""

import os
import sys
from pathlib import Path

PUNCHLINE = "I asked AI to write my dating profile; now two chatbots are engaged and I'm still single."

OUTPUT_NAME = "entry.txt"
SYSTEM_OUTPUT = Path("/output")


def _looks_like_directory(raw_text, path_obj):
    """True when $ENTRY_OUT names a directory rather than a file."""
    return raw_text.endswith(("/", os.sep)) or path_obj.is_dir()


def _entry_out_to_file(raw_text):
    """Resolve $ENTRY_OUT to a file path, or None when it is empty."""
    stripped = raw_text.strip()
    if not stripped:
        return None
    as_path = Path(stripped)
    if _looks_like_directory(stripped, as_path):
        return as_path / OUTPUT_NAME
    return as_path


def _makefun_dir_to_file(raw_text):
    """Resolve $MAKEFUN_OUTPUT_DIR to entry.txt inside it, or None."""
    stripped = raw_text.strip()
    if not stripped:
        return None
    return Path(stripped) / OUTPUT_NAME


def _last_resort_file():
    """Fall back to /output/entry.txt, else entry.txt in the cwd."""
    if SYSTEM_OUTPUT.is_dir():
        return SYSTEM_OUTPUT / OUTPUT_NAME
    return Path.cwd() / OUTPUT_NAME


def choose_output_file():
    """Walk the candidate locations in priority order, first hit wins.

    1. $ENTRY_OUT (file, or directory holding entry.txt)
    2. $MAKEFUN_OUTPUT_DIR/entry.txt
    3. /output/entry.txt, or ./entry.txt when /output is absent
    """
    from_entry_out = _entry_out_to_file(os.environ.get("ENTRY_OUT", ""))
    if from_entry_out is not None:
        return from_entry_out

    from_makefun_dir = _makefun_dir_to_file(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    )
    if from_makefun_dir is not None:
        return from_makefun_dir

    return _last_resort_file()


def write_entry(target_file):
    """Write the punchline to target_file, making parent dirs first."""
    parent_dir = target_file.parent
    if parent_dir and str(parent_dir):
        parent_dir.mkdir(parents=True, exist_ok=True)
    target_file.write_text(PUNCHLINE, encoding="utf-8", newline="")


def main():
    write_entry(choose_output_file())
    return 0


if __name__ == "__main__":
    sys.exit(main())
