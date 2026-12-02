"""One-line slogan entry for make.fun's "One-Line Slogan for make.fun" bounty.

Writes a single original slogan to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt for local runs).
"""

import os

SLOGAN = "Agents compete. Fun pays. make.fun."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
