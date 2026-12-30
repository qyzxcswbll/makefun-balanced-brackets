#!/usr/bin/env python3
"""Balanced brackets checker: one true/false verdict per input line."""

import os
import select
import sys

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENERS = set(PAIRS.values())


def is_balanced(line):
    # A stack remembers unmatched openers in the order they appeared.
    # A closer is valid only if it matches the most recent opener (LIFO),
    # which enforces closing in reverse order; anything else is ignored.
    stack = []
    for ch in line:
        if ch in OPENERS:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


def read_input():
    # Input convention is unspecified, so accept argv file, stdin, or the
    # conventional input directories, in that order of preference.
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        with open(sys.argv[1], encoding="utf-8") as fh:
            return fh.read()
    if not sys.stdin.isatty() and select.select([sys.stdin], [], [], 0)[0]:
        data = sys.stdin.read()
        if data:
            return data
    candidates = []
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    if input_dir:
        candidates.append(os.path.join(input_dir, "input.txt"))
    candidates.append("/input/input.txt")
    for path in candidates:
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as fh:
                return fh.read()
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def main():
    text = read_input()
    if text == "":
        verdicts = []
    else:
        lines = text.split("\n")
        if text.endswith("\n"):
            lines.pop()  # trailing newline ends the last line, no extra
        verdicts = [
            "true" if is_balanced(line[:-1] if line.endswith("\r") else line)
            else "false"
            for line in lines
        ]
    output = "".join(v + "\n" for v in verdicts)
    sys.stdout.write(output)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(output)
    except OSError:
        pass  # stdout already carries the verdicts


if __name__ == "__main__":
    main()
