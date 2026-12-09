#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message to /output/entry.txt.

Deterministic, standard library only, no network access.
"""

import os

ENTRY = "Fix checkout before the weekend notices"


def main():
    if not 1 <= len(ENTRY) <= 100 or not ENTRY.strip():
        raise SystemExit("entry line violates the 1-100 char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
