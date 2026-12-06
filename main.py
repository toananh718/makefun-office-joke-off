"""The One-Sentence Office Joke-Off — make.fun entry.

The joke is the open-plan office itself: everyone can hear you sigh
all day, but nobody can hear you ask for a raise. Transparency has
limits, and they start at your salary.

Writes the one-liner to /output/entry.txt.
"""

import os

LINE = (
    "Our office has an open-plan layout, which means everyone can hear "
    "you sigh, but nobody can hear you ask for a raise."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_line(text: str) -> str:
    """Write the line to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_line(LINE))
