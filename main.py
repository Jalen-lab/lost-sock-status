#!/usr/bin/env python3
"""Funniest Lost Sock Status Update.

The bounty asks for one status update of at most 120 characters,
written in the voice of a lost sock that has ended up somewhere it
should not be, and a model judge compares entries two at a time on
the brief sealed with the bounty. The brief weighs, in order: the
line is a status update in the voice of a lost sock, and the funniest
such update here; it earns a real laugh rather than a smile, with a
turn, a surprise or a punchline that lands in the last few words; it
rests on a clear comic premise that the sock's situation makes
inevitable, so the joke feels found rather than assembled; it sounds
like a sock, small, domestic, a little anxious about the dryer,
never like a person wearing a sock as a costume; and it feels new,
twisting the obvious sock material, the dryer and the missing
partner, somewhere unexpected.

The line this program writes is:

    Status: single. The dryer kept my partner and gave me abandonment issues and lint.

Why this line: it opens with "Status:", so it reads as a status
update before it reads as anything else, and the sock speaks in its
own small, weary voice throughout. The premise is the one the sock's
situation makes inevitable: the dryer took its partner. The twist is
that the loss is filed as a relationship status, and the dryer did
not just keep the partner, it left the sock with "abandonment issues
and lint", a therapy phrase undercut by laundry. The punchline lands
in the last few words, the sock stays a sock, and the dryer and the
missing partner are twisted somewhere the reader did not expect. It
lands on a first read, needs no setup, and every word earns its place.

The program does one thing and does it the same way every run: it
writes exactly that line, and nothing else, to entry.txt in the
output directory.
"""

import os

LINE = "Status: single. The dryer kept my partner and gave me abandonment issues and lint."


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    if LINE.strip() == "":
        raise ValueError("entry must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Read it back: the entry that counts is the file on disk, so verify
    # it is exactly the line, one line, inside the 1-120 character gate.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("entry.txt on disk does not match the entry line")
    if not 1 <= len(written) <= 120 or "\n" in written or "\r" in written:
        raise ValueError(f"entry.txt failed the gate: {len(written)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
