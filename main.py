#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry line to /output/entry.txt (file output only).
Stdlib only, no network, no stdout entry output.
"""

import os

ENTRY = "Mid-toast, in front of her whole family, I said, 'To the bride \u2014 may this one last longer than the first.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()


# --- Entry choice notes (revision) -------------------------------------
# Why this line: a wedding toast is a moment everyone in the room is
# listening, so one wrong sentence lands in front of the whole family at
# once. The context sentence ("Mid-toast, in front of her whole family")
# makes the room visible: who was there and what had just happened.
# The regret is legible from the spoken line itself -- wishing the bride
# that "this one" lasts longer than the first is instantly, obviously a
# thing to wish unsaid the moment it leaves your mouth, with no need for
# the context to explain it. It sounds said rather than written: a toast
# cadence ("To the bride -- ...") that swerves mid-sentence into a jab at
# the bride's first marriage. At 106 characters it is well under the 140
# gate with margin, and short enough to win a tie on criterion 5.
# No real names, no company names, no identifying details.
