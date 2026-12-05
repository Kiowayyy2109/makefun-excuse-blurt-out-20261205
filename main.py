"""The Excuse You Blurt Out After Wiping Production.

Writes one line — the excuse a developer blurts in the first second
after deleting the production database — to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters.
"""

import os

LINE = "I swear the terminal was on staging — the tab literally said prod, but in a very small font."

# Gate self-check: the sealed scorer only judges UTF-8 text of 1 to 140
# characters. Fail loudly here rather than ship an invalid entry.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate needs 1-140"
assert LINE.strip(), "line must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the judged text is exactly LINE, byte for byte.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
