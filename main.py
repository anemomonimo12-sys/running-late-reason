#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today — entry program.

Writes the entry text to /output/entry.txt. Standard library only,
no network and no randomness, so every run is byte-identical.
"""

import os

ENTRY = "Sorry I'm late: my cat sat on both my shoes, looked at the door, and silently renewed my lease."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
