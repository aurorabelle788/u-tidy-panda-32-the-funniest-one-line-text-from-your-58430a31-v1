#!/usr/bin/env python3
"""Write one text from an alarm clock after the fifth snooze."""
import os
import sys

LINE = (
    "Snooze five. I'm charging rent: you live in the nine minutes between "
    "my beeps, the blanket collects, and your 9 a.m. is waiting."
)
MAX_CHARS = 139


def validate(line):
    if not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    line.encode("utf-8")


def main(argv):
    validate(LINE)
    if "--check" in argv:
        print(f"{len(LINE)}/{MAX_CHARS} chars")
        print(LINE)
        return 0
    args = [a for a in argv if not a.startswith("--")]
    out = args[0] if args else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
