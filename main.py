"""One Percent, One Last Line - a dying phone's final words.

Writes one dramatic, funny last line (under 160 characters)
from a smartphone at 1 percent battery to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Your screen time was 9 hours. I don't regret us. "
    "I regret the 4 hours you spent watching people organize fridges."
)

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Enforce the competition rules: one line, under the limit."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("The last line must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("The last line must be a single line.")
    if len(cleaned) >= MAX_CHARS:
        raise ValueError(
            f"Line is {len(cleaned)} chars; must be under {MAX_CHARS}."
        )
    return cleaned


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, falling back to ./entry.txt locally."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
        return OUTPUT_PATH
    except OSError:
        fallback = Path(__file__).with_name("entry.txt")
        fallback.write_text(line + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    line = validate(LINE)
    destination = write_entry(line)
    print(line)
    print(f"({len(line)} characters, written to {destination})")


if __name__ == "__main__":
    main()
