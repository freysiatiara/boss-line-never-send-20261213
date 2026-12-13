#!/usr/bin/env python3
"""Entry for One Line to Your Boss You'd Never Send.

Mechanism: one exact boss moment (the agenda-less 'quick sync' invite,
14 people, my name last) plus a sharp final turn (hostage note), instead
of a generic work complaint. The crowded angles in this field were the
renamed final file, the 2am ping and the stolen all-hands idea, so this
line attacks a different, equally relatable moment.
"""

import os

LINE = (
    "Thanks for the 30-minute 'quick sync' — no agenda, 14 people, "
    "my name last; I've seen hostage notes with more context and "
    "fewer witnesses."
)

LIMIT = 200


def main():
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError("line length %d outside 1-%d" % (len(LINE), LIMIT))
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
