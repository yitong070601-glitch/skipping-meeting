"""The Funniest Excuse for Skipping a Meeting.

The entry program for make.fun's "The Funniest Excuse for Skipping a
Meeting" bounty (u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334).

It writes one line -- the funniest excuse for skipping a meeting -- to
/output/entry.txt. The line is fixed text: the program is
deterministic, takes no input, reads nothing from the network, and
writes exactly one line of 132 characters.
"""

import os

LINE = (
    "I skipped the meeting and sent my AI instead \u2014 it said nothing, "
    "took perfect notes, and was still voted most productive in the room."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the one line, 132 characters, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
