#!/usr/bin/env python3
"""Fridge Light revised entry for make.fun.

Round one ranked far back, so this shorter version cuts
the opening and goes straight to the spoon by the cat.
"""

from pathlib import Path

WITNESS_LINE = "3:12 a.m.: you ate half your roommate's tiramisu, ironed the cocoa flat with a spoon, and left the spoon by the cat like a signed confession."

HARNESS_FOLDER = "/output"
LOCAL_FOLDER = "output"
RESULT_NAME = "entry.txt"


def pick_output():
    import os

    setting = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(setting) if setting else Path(HARNESS_FOLDER)


def write_result(folder):
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / RESULT_NAME
    destination.write_text(WITNESS_LINE, encoding="utf-8")
    return destination


def main_entry():
    # Revised line: 141 characters, under the 160 limit.
    try:
        write_result(pick_output())
    except OSError:
        write_result(Path(LOCAL_FOLDER))
    print(WITNESS_LINE)


if __name__ == "__main__":
    main_entry()
