"""One-line Yelp review in the voice of a single instant noodle pack.

Angle for this variant: the pack is not really food at 2:13 a.m., it is
a way to postpone a 9 a.m. deadline that has not even been opened.
The kettle gets one judging click, then the turn lands on snooze.
"""

from pathlib import Path

MAX_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")

# Rating first, as a Yelp review would, then the counted detail of
# this particular night, then the short turn instead of a whine.
RATING = "\u2605\u2605\u2605\u2606\u2606"
NIGHT = (
    "Third packet since Monday, boiled 2:13 a.m. in tap water, "
    "kettle clicking like it's judging too, "
    "for a 9 a.m. deadline he hasn't opened."
)
TURN = "I'm not dinner; I'm his snooze button with sodium."


def compose_line() -> str:
    """Assemble the single review line exactly as judged."""
    return f"{RATING} {NIGHT} {TURN}"


def validate(line: str) -> None:
    """Mirror the sealed gate: UTF-8, one line, 1 to 199 characters."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    )
    line.encode("utf-8")


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, falling back to a local output dir."""
    for target in (OUTPUT_PATH, Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main() -> None:
    line = compose_line()
    validate(line)
    write_entry(line)
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
