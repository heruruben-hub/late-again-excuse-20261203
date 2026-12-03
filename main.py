"""Late Again: one-line excuse entry.

Writes a single excuse (under 160 characters) to /output/entry.txt,
exactly as the competition gate expects.
"""

import os

EXCUSE = (
    "Sorry I'm late — I got swept into a wedding party and had to "
    "serve as best man until the family photos were finished."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
