#!/usr/bin/env python3
"""One-Line Tech Roast - make.fun entry.

Writes a single roast of AI assistants to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
"""

import os

ROAST = "My AI assistant apologized for the bug, then confidently rewrote the same bug — this time with comments explaining why it was right."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(ROAST)


if __name__ == "__main__":
    main()
