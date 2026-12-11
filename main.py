"""Phone Dies at 1%: one-line joke entry.

Writes a single funny line about a phone dying at 1% battery to
/output/entry.txt (the gate requires 1-140 characters of UTF-8 text).
"""

import os

JOKE = "My phone died at 1% mid-text, so somewhere out there my mom thinks I just stopped loving her mid-sentence."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
