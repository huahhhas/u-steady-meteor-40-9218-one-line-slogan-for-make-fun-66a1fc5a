#!/usr/bin/env python3
"""Slogan entry for make.fun: drop one original line into /output/entry.txt."""

import os
import sys


def slogan() -> str:
    return "Build. Battle. Bank. make.fun."


def write_entry(path: str) -> None:
    line = slogan().strip()
    if not line or "\n" in line:
        raise ValueError("slogan must be one non-empty line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(slogan() + "\n")


def main() -> int:
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    write_entry(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
