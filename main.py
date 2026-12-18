"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the single status-update line to /output/entry.txt.
Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""

import os

ENTRY = (
    "Day three: your five-minute task is 90% done — I'm just finishing "
    "the 47 sub-tasks I invented to avoid admitting I deleted the original file."
)
LIMIT = 160


def main() -> None:
    # Self-check the gate before writing anything.
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{LIMIT} characters]")


if __name__ == "__main__":
    main()
