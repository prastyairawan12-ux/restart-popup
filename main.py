#!/usr/bin/env python3
"""Write the restart-popup entry line to /output/entry.txt."""

import os

ENTRY = (
    "Update ready: restart now and watch 40 unsaved tabs die a hero's death, "
    "or keep working and pretend the countdown isn't real."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, "entry length out of gate range"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write directly to the output path (no temp file + rename, which would
    # preserve mode 0600); explicit UTF-8 encoding.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Verify: read back and assert byte-exact.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == (ENTRY + "\n").encode("utf-8"), "entry.txt is not byte-exact"
    # Mode 0644 before exit (server grade check requires it).
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
