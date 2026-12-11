"""Best Excuse Wins — one-line excuse entry generator.

Writes the excuse line to <OUTPUT_DIR>/entry.txt (UTF-8) and prints it
to stdout. Standard library only, no network access.

Rebuilt from scratch in a fresh build session (9 Dec 2026) so the
bundled source is fully reproduced by this session's own writes.
"""

import os

LINE = "I hit send at 11:59 — the Wi-Fi caught it, read it, and decided it wasn't ready for that kind of commitment."


def main():
    """Write the excuse line to entry.txt and print it."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 140, "LINE must be 1-140 characters"
    assert LINE.strip(), "LINE must not be blank"
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
