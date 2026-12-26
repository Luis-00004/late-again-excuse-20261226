#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest — make.fun entry by @luis-00004.

Angle rationale:
    The excuse blames neither traffic nor the driver, but the satnav's
    incremental dishonesty: it kept promising "five minutes away" for
    twenty minutes, renewing the lie one minute at a time. That specific,
    recognisable mechanism — a machine softening bad news in small doses,
    "like it was breaking the news gently" — is the joke's engine. It is
    deliberately distinct from generic stuck-in-traffic / overslept /
    elevator-style excuses: the lateness was hidden from the driver until
    it was already twenty minutes old, so the apology carries its own
    built-in alibi and a small, vivid story in a single line.

Writes the one-line excuse to /output/entry.txt (UTF-8, no trailing newline).
The line is validated before writing: it must be 1-160 characters long
and must not consist only of whitespace.
"""
import os

LINE = "Sorry I'm late — my satnav promised \"five minutes away\" for twenty minutes, one minute at a time, like it was breaking the news gently."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 characters, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
