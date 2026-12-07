"""Entrypoint: write one GPS joke line to /output/entry.txt."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from helper import gps_line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(gps_line())


if __name__ == "__main__":
    main()
