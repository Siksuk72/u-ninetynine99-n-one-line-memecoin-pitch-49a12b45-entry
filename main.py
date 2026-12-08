"""One-Line Memecoin Pitch: SNOOZE.

Writes a single invented memecoin name plus a one-sentence straight-face
pitch to /output/entry.txt (UTF-8, 1-160 characters).

The pitch is one line: the coin's name is the joke's setup (a snooze
button) and its payoff (nine more minutes, forever) at once.
"""

import os

ENTRY = (
    "SNOOZE is the memecoin that hits snooze on your portfolio \u2014 "
    "nine more minutes, every nine minutes, forever."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
