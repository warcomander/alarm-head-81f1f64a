#!/usr/bin/env python3
"""One line said to an alarm clock by someone who will not get up.

The bargain is pure half-asleep logic: five more minutes, because the
getting-up has already been attempted in his head and it went terribly.
He is not refusing to rise; he is reporting back from a failed rehearsal
and asking the clock to honour the result. The deadpan report is the
twist: the dry run counts, the verdict is in, and snooze is just the
paperwork. No winking, no explanation, one muttered line.
"""

import os

ENTRY = "Five more. I already got up in my head and it went terribly."


def check_entry(line: str) -> str:
    """Gate the line before it ships: one line, 1-160 chars, no wrapper.

    The brief wants exactly one line muttered to the alarm clock. This
    check refuses multi-line text, overlong lines, and a quote wrapped
    around the whole sentence, so a future edit cannot silently break
    the format while chasing a sharper punchline. "Five more" must stay
    first: the snooze bargain lands before the excuse explains it, and
    "terribly" must stay last, because the deadpan verdict on the
    rehearsal is the whole joke.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")
    return line


def main() -> None:
    line = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
