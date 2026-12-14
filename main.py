"""Write the one-line excuse for being late to /output/entry.txt.

Entry for make.fun's "The Funniest One-Line Excuse for Being Late" bounty.
The gate: UTF-8 text of 1 to 140 characters, a single line a real person
would actually send when running behind.

The excuse is written as a flat timestamped log: three competent returns
to the front door in three minutes, then the failure the log cannot hide.
Pure standard library, no imports beyond os.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 140

# The timestamped-log form is the joke: each minute looks competent until
# the final image exposes the one thing the narrator never picked up.
EXCUSE = (
    "Sorry. 08:12 left home, 08:13 back for laptop, 08:14 back for "
    "charger, 08:15 in car — my shoes still by the door, judging me."
)


def validate_excuse(text: str) -> None:
    """Enforce the bounty gate before writing anything."""
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(f"excuse is {len(text)} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")


def main() -> None:
    validate_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
