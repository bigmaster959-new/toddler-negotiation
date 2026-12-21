"""Toddler's One-Line Negotiation.

Writes one funny line (1-120 characters) that a toddler says while
negotiating one more story with a parent to /output/entry.txt.
Pure standard library.

The joke: the toddler opens like a tiny union negotiator, offering
an impossibly grand concession -- sleeping forever, no take-backs --
in exchange for one more story, then quietly carves out the escape
clause every parent knows is coming (water breaks), citing Bunny
as the legal authority who approved it.
"""

from pathlib import Path

LINE = (
    "Final offer: one more story, I'll sleep forever, no take-backs "
    "-- water breaks don't count, I checked with Bunny."
)

LIMIT = 120  # gate: 1..120 characters, single line


def validate(line: str) -> str:
    """Return the line if it passes the gate rules, else raise."""
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line is {len(line)} chars, must be 1..{LIMIT}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return line


def main() -> None:
    """Validate the line, then write it as UTF-8 to /output/entry.txt."""
    line = validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
