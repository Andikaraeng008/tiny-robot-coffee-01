"""Tiny Robot Coffee Buddy Art Jam entry.

Writes the original tiny-robot-with-coffee picture (robot.png, kept in
this repository) to the absolute output path the grader reads:
the file /output/entry.png
"""

import os
import shutil

IMAGE_NAME = "robot.png"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1048576

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, OUTPUT_NAME)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    if not os.path.isfile(source):
        raise FileNotFoundError("robot picture missing: " + source)
    if os.path.getsize(source) > MAX_BYTES:
        raise ValueError("robot picture exceeds the 1 MiB gate")
    with open(source, "rb") as handle:
        header = handle.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("robot picture is not a whole PNG file")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(source, OUTPUT_FILE)


if __name__ == "__main__":
    main()
