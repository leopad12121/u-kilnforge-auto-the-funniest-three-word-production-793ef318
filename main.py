"""Emit the outage-alert entry.

The joke is a three-word status followed by a parenthetical
that quietly admits the cache purge took the database with it.
Output is constant, so every run writes identical bytes.
"""

import os

# Alert first, confession second: the database's polite regards
# land harder than a plain statement of the damage would.
ALERT = "Cache Cleared Everything "
ASIDE = "(the database sends its regards)"
ENTRY_TEXT = ALERT + ASIDE  # 57 characters, cap is 140


def destination():
    """Directory the runner reserved for the entry file."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    # Read the file back and compare, so a truncated write
    # fails loudly here instead of at the character gate.
    with open(target, encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY_TEXT, "entry.txt was not written in full"
    print(f"entry.txt holds {len(saved)} characters")


if __name__ == "__main__":
    main()
