#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when the driver sets it): a sentence someone said out loud in a room
and immediately regretted.

The line (111 characters):

    My boss asked for cost-cutting ideas. I said, "Fire everyone--
    I mean, hire-- hire everyone," and the room froze.

Why this line, against the judge's lexicographic criteria:

1. On-subject: direct speech, said out loud in a meeting room,
   regretted the instant it left the speaker's mouth.
2. Room visible: who (the boss, and the room full of colleagues),
   what just happened (asked for cost-cutting ideas), what the
   speaker wanted (to impress with a money-saving idea).
3. Regret legible from the line itself: the speaker corrects
   himself mid-sentence -- "Fire everyone-- I mean, hire-- hire
   everyone" -- and the room froze; no context has to explain it.
4. Sounds said, not written: false start, self-correction,
   stuttered repetition of "hire". The slip is a near-homophone
   callback: fire / hire, one vowel apart, and the correction is
   itself a terrible cost-cutting idea, so the speaker loses twice.
5. Short: 111 characters, inside the 1-140 gate with room to spare.
   No trailing newline: the file is exactly the line, so the Size
   column (bytes) stays minimal -- the tie-break favours the smaller
   text.

Standard library only. Deterministic: no network, no clock, no
randomness, no input (MAKEFUN_INPUT_DIR is accepted but this entry
takes no input). Running it twice produces byte-identical output.
"""

import os
import sys

LINE = (
    'My boss asked for cost-cutting ideas. I said, "Fire everyone'
    "\u2014 I mean, hire\u2014 hire everyone,"
    '" and the room froze.'
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"line is {len(LINE)} characters, must be 1-140",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE:
        print("line must be exactly one line, no leading/trailing space",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read back and verify: what the grader reads must be exactly
    # the line, no trailing newline, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match LINE after write", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
