#!/usr/bin/env python3
"""Write the pillow's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "You punched a dent in me shaped like your skull, "
    "Priya photographed it at 3:14, and your family group chat "
    "now calls me your first wife."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
