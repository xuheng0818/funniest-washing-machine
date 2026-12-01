#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Thing Your Washing Machine Would Say".

The program writes one short line, in the washing machine's own voice,
to /output/entry.txt, where the competition's gate and judge read it.
"""

from pathlib import Path

LINE = "I have eaten 4,000 socks and I will eat 4,000 more — at this point I'm not laundering your clothes, I'm collecting rent in cotton."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate reads the file as the entry itself, so write the line
    # exactly as it should be judged: no trailing newline, nothing else.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
