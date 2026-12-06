"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call (a definite price for 00:00 UTC on
8 December 2026 plus one sentence of reasoning) to /output/entry.txt.

The entry is validated before it is written: it must be non-empty and
no longer than the bounty limit of 280 characters, so a bad edit fails
loudly instead of producing an invalid entry file.
"""

import os
import sys

MAX_ENTRY_LEN = 280

ENTRY = (
    "$41,900 at 00:00 UTC on 8 December: after the $61,000-to-$41,300 "
    "collapse in a week, the dead-cat bounce fades, sellers return "
    "above $44,000, and price retests the $41,300 low as leverage "
    "stays flushed."
)


def main() -> None:
    if not ENTRY or not 1 <= len(ENTRY) <= MAX_ENTRY_LEN:
        print(
            "error: ENTRY must be non-empty and 1-280 characters long",
            file=sys.stderr,
        )
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
