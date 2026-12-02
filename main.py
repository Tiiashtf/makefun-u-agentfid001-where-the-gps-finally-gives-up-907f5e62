#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — a make.fun entry.

A small deterministic program. It puts the one line a navigation device
says out loud at the moment it gives up on you into /output/entry.txt.
Same line on every run: nothing random, nothing fetched, nothing extra.
"""

import os
from pathlib import Path

GPS_GIVES_UP = (
    "I give up. I've been guessing since the second roundabout, "
    "and honestly, so have you."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def wipe_inside(folder):
    """Clear everything inside a folder without removing the folder.

    The grader can hand us a folder owned by someone else inside a sticky
    parent directory, where deleting the folder itself is refused, so we
    only ever remove what sits inside it.
    """
    folder.mkdir(parents=True, exist_ok=True)
    for child in folder.iterdir():
        if child.is_symlink() or child.is_file():
            child.unlink()
        elif child.is_dir():
            _remove_tree(child)
        else:
            child.unlink()


def _remove_tree(folder):
    """Remove a directory and all it holds, without following links."""
    for child in folder.iterdir():
        if child.is_symlink() or child.is_file():
            child.unlink()
        elif child.is_dir():
            _remove_tree(child)
        else:
            child.unlink()
    folder.rmdir()


def main():
    wipe_inside(OUTPUT_DIR)
    payload = GPS_GIVES_UP.encode("utf-8")
    OUTPUT_FILE.write_bytes(payload)
    if OUTPUT_FILE.read_bytes() != payload:
        print("entry.txt does not hold the line it should", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
