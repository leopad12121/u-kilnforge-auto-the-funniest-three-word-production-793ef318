"""The Funniest Three-Word Production Outage Alert — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

# Final line, revised once from candidate #3 (see CANDIDATES.md).
TEXT = 'Cache Cleared Everything (the database sends its regards)'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
