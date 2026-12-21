#!/usr/bin/env python3
"""One-line verdict: AI stocks or Bitcoin, one year out.

The entry argues the cash-flow side: AI names compound earnings,
while Bitcoin's only inflow is the next believer. This script just
guards the approved line and emits it byte-for-byte.
"""
import os
import sys

ENTRY = (
    "AI stocks outperform Bitcoin over the next year: earnings compound, "
    "while Bitcoin's only cash flow is the next believer."
)
LIMIT = 180


def check(text):
    """Reject anything that would skew the verbatim comparison."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry contains a double space")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")


def destination():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    return os.path.join(out, "entry.txt")


def emit(text, path):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.replace(tmp, path)


def main():
    try:
        check(ENTRY)
    except ValueError as err:
        print(f"[reject] {err}", file=sys.stderr)
        return 1
    path = destination()
    emit(ENTRY, path)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{LIMIT} chars -> {path}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
