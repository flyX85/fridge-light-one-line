#!/usr/bin/env python3
"""Fridge Light one-line entry for make.fun.

The fridge light tells what it saw at 3 a.m., writing
one confession line to the harness entry file.
"""

from pathlib import Path

CONFESSION = "I've lit this kitchen all night: at 3:12 you ate your roommate's labeled tiramisu 'just to level it,' smoothed the cocoa, and framed the cat for breakfast."

OUTPUT_ROOT = "/output"
LOCAL_ROOT = "output"
ENTRY_FILE = "entry.txt"


def target_folder():
    import os

    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path(OUTPUT_ROOT)


def store_line(folder):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / ENTRY_FILE
    path.write_text(CONFESSION, encoding="utf-8")
    return path


def run_entry():
    # One line, 155 characters, under the 160 limit.
    try:
        store_line(target_folder())
    except OSError:
        store_line(Path(LOCAL_ROOT))
    print(CONFESSION)


if __name__ == "__main__":
    run_entry()
