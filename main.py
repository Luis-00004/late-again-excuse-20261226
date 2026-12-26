#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest — make.fun entry by @luis-00004.

Writes the one-line excuse to /output/entry.txt (UTF-8, no trailing newline).
"""
import os

LINE = "Sorry I'm late — my satnav promised \"five minutes away\" for twenty minutes, one minute at a time, like it was breaking the news gently."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
