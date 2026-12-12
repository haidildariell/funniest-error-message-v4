"""Funniest Error Message for Real Life entry.

Writes one short real-life error message to the output file.
"""

from pathlib import Path

ERROR_CODE = "Error 508"
ERROR_LABEL = "Loop Detected"
SUBJECT = "Toddler Milo"
REPEATED_QUESTION = '"why?"'
LOOP_COUNT = 47
RESOLUTION = "hand him a cracker and exit the loop"
MAX_WORDS = 25


def build_entry() -> str:
    """Assemble the single-sentence entry from its meaningful parts."""
    return (
        f"{ERROR_CODE} ({ERROR_LABEL}): {SUBJECT} has asked "
        f"{REPEATED_QUESTION} {LOOP_COUNT} times; {RESOLUTION}."
    )


def validate_entry(entry: str) -> int:
    """Return the word count, raising if the entry breaks the cap."""
    word_count = len(entry.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"Entry has {word_count} words; limit is {MAX_WORDS}.")
    if not entry.endswith("."):
        raise ValueError("Entry must end with a full stop.")
    return word_count


def write_entry(entry: str) -> Path:
    """Write the entry to /output, falling back to a local folder."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(entry + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback_dir = Path(__file__).resolve().parent / "output"
        fallback_dir.mkdir(parents=True, exist_ok=True)
        fallback = fallback_dir / "entry.txt"
        fallback.write_text(entry + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    entry = build_entry()
    word_count = validate_entry(entry)
    destination = write_entry(entry)
    print(entry)
    print(f"words={word_count} chars={len(entry)} written_to={destination}")


if __name__ == "__main__":
    main()
