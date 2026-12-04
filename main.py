#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry.

Writes a day-by-day seven-day desk-break plan for office workers
(one routine per day, five minutes or less, no equipment) to
/output/entry.txt.
"""

import os

TEXT = """Seven-Day Desk-Break Plan (5 min, no equipment)
Day 1 \u2014 Neck & shoulders: slow neck rolls 30s each way, shoulder rolls 10x, chin tucks 10x. 9:30am.
Day 2 \u2014 Eyes: 20-20-20 rule \u2014 every 20 min look 20 ft away 20s; palm eyes 1 min. 11am.
Day 3 \u2014 Spine: seated twist 30s each side, cat-cow in chair 10x, stand and reach up 30s. 3pm.
Day 4 \u2014 Hands & wrists: wrist circles 30s, finger spreads 10x, prayer stretch 30s. 10am.
Day 5 \u2014 Legs: seated marches 1 min, ankle circles 30s each, stand, 10 slow squats to chair. 2pm.
Day 6 \u2014 Posture: wall angels 10x, shoulder-blade squeezes 10x, sit tall 1 min. 11am.
Day 7 \u2014 Breathe: box breathing 4-4-4-4 for 2 min, neck stretch 30s each side. 4pm."""

# The gate allows 1 to 1000 characters; fail loudly instead of writing
# an entry the scorer would refuse.
MAX_CHARS = 1000


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
