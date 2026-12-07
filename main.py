"""Indonesia in One Line — a single inviting line about Indonesia.

Writes the entry line to /output/entry.txt, enforcing the 280-character
ceiling from the bounty gate before anything is written out. The line is
written exactly as-is, with no trailing newline, so the gate counts the
same characters the judge will see.
"""

import os

INDONESIA_LINE = (
    "Sunrise over a volcano, lunch in a night market, and by sunset you're "
    "barefoot on a beach in Bali wondering why you ever waited — Indonesia "
    "isn't a trip, it's the place your everyday life keeps apologizing to."
)

if not 1 <= len(INDONESIA_LINE) <= 280:
    raise SystemExit(
        f"entry is {len(INDONESIA_LINE)} characters; must be 1-280"
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(INDONESIA_LINE)
