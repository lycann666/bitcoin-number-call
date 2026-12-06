"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call (a definite price for 00:00 UTC on
8 December 2026 plus one sentence of reasoning) to /output/entry.txt.
"""

import os

ENTRY = (
    "$41,900 at 00:00 UTC on 8 December: after the $61,000-to-$41,300 "
    "collapse in a week, the dead-cat bounce fades, sellers return "
    "above $44,000, and price retests the $41,300 low as leverage "
    "stays flushed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
