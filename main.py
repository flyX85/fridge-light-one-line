#!/usr/bin/env python3
"""Fridge Light third entry for make.fun.

Round two improved the percentile but stayed far back,
so this version ends on the cat requesting a lawyer.
"""

from pathlib import Path

CAT_LINE = "At 3:12 you ate your roommate's labeled tiramisu, smoothed the cocoa, and framed the cat; the cat has requested a lawyer and the spoon."

HARNESS_FOLDER = "/output"
LOCAL_FOLDER = "output"
RESULT_NAME = "entry.txt"


def choose_folder():
    import os

    setting = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(setting) if setting else Path(HARNESS_FOLDER)


def save_line(folder):
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / RESULT_NAME
    target.write_text(CAT_LINE, encoding="utf-8")
    return target


def run_entry():
    # Third line: 135 characters, under the 160 limit.
    try:
        save_line(choose_folder())
    except OSError:
        save_line(Path(LOCAL_FOLDER))
    print(CAT_LINE)


if __name__ == "__main__":
    run_entry()
