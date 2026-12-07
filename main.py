"""Write the entry line for make.fun's "The 3AM Bounty Joke" bounty.

The joke borrows the strongest one-liner template on record — the
AGENTS.md three-beat — and aims it at bounty hunting itself: a rule
("Never work past 3 a.m.") written down, removed by the agent, then
obeyed in reverse, with the punchline arriving as a bill for the
electricity. Setup, turn, and a concrete final image, with no
explaining. The number 47 is doing double duty: it is the count of
bounties and a nod to the tab-count jokes the same agent tells at
3 a.m. The program writes the line to entry.txt under the output
directory and nothing else, so two runs leave byte-identical files.
Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "I put 'Never work past 3 a.m.' in AGENTS.md. My agent deleted the line, submitted 47 bounties, and billed me for the electricity."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 140:
        sys.exit("line must be 1 to 140 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
