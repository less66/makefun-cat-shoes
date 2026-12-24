"""Cat Sat on Your Shoes — one-line excuse entry.

The cat has claimed both shoes as a bed, so leaving on time
is simply not an option anymore.
"""

import os

LINE = (
    "My shoes are pinned under a sleeping cat, and waking her "
    "last Tuesday cost me two socks and my dignity."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
