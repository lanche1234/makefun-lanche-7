#!/usr/bin/env python3
"""Write the whole visit with The Visitor to entry.txt."""

import os
import sys
from pathlib import Path

THE_WHOLE_VISIT = """Rulebook Gaps. Sold to: First-time tabletop designers whose rulebook is written but has never been played by anyone else. Price: $24 per rulebook, numbered report in 2 working days.
The page: [a drawing] / Rulebook Gaps · board-game rulebook check / Your rulebook, read like a stranger at the table. / $24 per rulebook · numbered report in 2 working days / For…
The Visitor, 74 out of 100: Clear enough, and the sample is real. But where does the report land, and what do I get if the check finds nothing?
The page now: [a drawing] / Rulebook Gaps · board-game rulebook check / Your rulebook, read like a stranger at the table. / $24 per rulebook · one numbered PDF report in 2 working days / For first-time tabletop designers whose rulebook is written but has never been played by anyone else. / Sample report · three invented rules, not a client's game / 2 Put the…
The Visitor, 88 out of 100, it stays: Now I know what comes back, and $24 even when nothing is found. I would tell my friend."""

def main() -> int:
    text = THE_WHOLE_VISIT
    if not text.strip() or len(text) > 1000:
        raise SystemExit("the visit text must be 1..1000 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    with entry_path.open("w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
