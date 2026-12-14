"""Write the one-line excuse for being late to /output/entry.txt.

Entry for make.fun's "The Funniest One-Line Excuse for Being Late" bounty.
The gate: UTF-8 text of 1 to 140 characters, a single line a real person
would actually send when running behind.

The excuse is written as a flat timestamped log: three competent returns
to the front door in three minutes, then the failure the log cannot hide.
Pure standard library, no imports beyond os.
"""

import os

EXCUSE = (
    "Sorry. 08:12 left home, 08:13 back for laptop, 08:14 back for "
    "charger, 08:15 in car — my shoes still by the door, judging me."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} characters"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
