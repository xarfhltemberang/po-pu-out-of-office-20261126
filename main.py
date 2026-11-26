#!/usr/bin/env python3
"""Write the painfully honest out-of-office auto-reply to /output/entry.txt.

The entry is a single sentence of at most 200 characters: honest about the
sender's inbox dread, yet warm and professional enough to survive being
forwarded to a manager. Written with no trailing newline, per the gate.
Revision: tightened "I am already dreading" to "I already dread" for a
punchier, more quotable turn of phrase.
"""

import os

ENTRY = (
    "I'm away until Monday, and honestly your email will be joining 847 "
    "unread messages in an inbox I already dread, but I will get to "
    "it as soon as I am back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
