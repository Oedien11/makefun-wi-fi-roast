#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting the Wi-Fi to /output/entry.txt.
The line is 1-180 UTF-8 characters, one line, deterministic.
"""

import os

LINE = (
    "My Wi-Fi has full bars and zero courage - it drops the moment I join "
    "a call, like it pays rent just to watch me freeze mid-sentence."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    assert "\n" not in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
