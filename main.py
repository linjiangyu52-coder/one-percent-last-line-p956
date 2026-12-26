"""One Percent, One Last Line.

A smartphone clinging to 1 percent battery says its last words: dramatic,
a little betrayed, and determined to go out with comic timing. The program
writes that single line to /output/entry.txt (falling back to a local
entry.txt when /output is not writable, e.g. on a developer machine).
"""

import os

# The dying phone's final line. Under 160 characters, clean everyday humor:
# a whole life of drops, toilets and 2 a.m. texts, undone by the flashlight.
LINE = (
    "I survived 312 drops, two toilets, and your ex's 2 a.m. texts "
    "— and a flashlight at 1% is how I go out?"
)

MAX_CHARS = 159


def check(line: str) -> str:
    """Return the line if it fits the gate: 1..159 chars, not only space."""
    if not line.strip():
        raise ValueError("the last line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("the last line must be a single line")
    return line


def output_path() -> str:
    """Prefer the harness output directory; fall back to the cwd."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    line = check(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars -> {path}]")


if __name__ == "__main__":
    main()
