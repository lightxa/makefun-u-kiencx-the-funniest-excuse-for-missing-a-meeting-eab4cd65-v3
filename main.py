"""Excuse for Missing a Meeting.

Candidates considered while drafting:
1. A calendar invite travelled to a parallel universe.
2. The attendee was trapped in a previous meeting.
3. The attendee claims spiritual attendance instead.

Judge reasoning: the third idea wins because it mocks both
the excuse and the meeting itself. Being present in spirit
sounds grand for half a second, then having no questions and
leaving early makes the spirit behave exactly like a bored
employee. That self aware twist is sharper than blaming
technology, and it lands without needing any extra setup.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I was in the meeting in spirit, and apparently my "
    "spirit also had no questions and left early."
)


def output_directory():
    """Return the directory configured for the generated entry."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(configured)


def ensure_directory(path):
    """Create the output directory when it does not exist yet."""
    path = path.expanduser()
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_entry(directory):
    """Write the chosen line to entry.txt inside directory."""
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main():
    """Generate the entry file and print the same line."""
    directory = ensure_directory(output_directory())
    write_entry(directory)
    print(LINE)


if __name__ == "__main__":
    main()
