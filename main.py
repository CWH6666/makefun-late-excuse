#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Draft candidates considered:
- My alarm went off, so I negotiated a ceasefire and lost.
- I was on time in a different timezone and decided to respect its culture.
- My cat sat on my keys like they owed her money.
- Traffic was fine; I sat in my car rehearsing this excuse until it sounded worse.
- I arrived early, panicked, drove home, and had to start the morning over.

The last one wins: it is specific, visual, deadpan, and nobody would
dare admit it out loud -- the punchline lands in one breath.
"""

import os
from pathlib import Path

LINE = "Sorry, I got here early, panicked, drove home, and had to start the morning over."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
