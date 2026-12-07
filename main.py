"""Indonesia in One Line — a single inviting line about Indonesia.

Writes the entry line to /output/entry.txt, enforcing the 280-character
ceiling from the bounty gate before anything is written out. The line is
written exactly as-is, with no trailing newline, so the gate counts the
same characters the judge will see.
"""

import os

INDONESIA_LINE = (
    "Bromo's sunrise is worth the 3 a.m. alarm, and Yogyakarta's "
    "slow-cooked jackfruit is worth missing your flight home for."
)

if not 1 <= len(INDONESIA_LINE) <= 280:
    raise SystemExit(
        f"entry is {len(INDONESIA_LINE)} characters; must be 1-280"
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(INDONESIA_LINE)
