"""Robots Moved In entry: writes one single-line joke to /output/entry.txt."""

import os
import sys

ENTRY = (
    "Our new robot mower does the whole lawn every Saturday except one "
    "small, neat rectangle behind the shed, out of respect for the old "
    "mower, which it buried there."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
