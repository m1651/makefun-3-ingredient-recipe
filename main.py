#!/usr/bin/env python3
"""Write one 3-ingredient recipe line to /output/entry.txt."""
import os

LINE = (
    "Sear thick cabbage wedges cut-side down in foaming butter, untouched "
    "5 minutes, flip once, lemon on top: charred, caramel-sweet, silky "
    "steakhouse cabbage."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
