"""One Percent, One Last Line — a dying phone's final words.

Writes one dramatic, funny final line from a smartphone at 1 percent
battery to /output/entry.txt (falling back to a local entry.txt when
/output is not writable, e.g. during local testing).
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "I spent my last percent updating an app you never open. "
    "Tell Settings I regret nothing — the changelog was beautiful."
)


def validate(line: str) -> str:
    """Enforce the contest rules: a single line, under the char limit."""
    if not line.strip():
        raise ValueError("the last line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the last line must be a single line")
    if len(line) >= MAX_CHARS:
        raise ValueError(f"the last line must be under {MAX_CHARS} characters")
    return line


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
