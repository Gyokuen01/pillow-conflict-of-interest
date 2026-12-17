#!/usr/bin/env python3
"""Signed, Your Future Ex-Pillow.

Midnight. One notification. The sender has no thumbs, no phone plan,
and absolutely no remaining patience.

This program exists to deliver a single sentence, and the sentence
is built like a tiny breakup letter. It opens with evidence: an
exact time, an exact count of nights, and the name of the man
responsible for all of them. It escalates when the pillow admits it
has stopped merely listening and has pressed send on the draft that
was supposed to stay buried in the notes app forever. It closes with
a signature that turns a complaint into a resignation.

No arguments are read. No environment is consulted. No dice are
rolled. The text below is the text that comes out, byte for byte,
on every machine, on every run, at every hour — although, for the
record, it reads best at midnight.
"""

from pathlib import Path

TITLE = "Signed, Your Future Ex-Pillow"

# Evidence first: pillows keep receipts, and this one kept count.
EVIDENCE = "00:00, pillow: 37 nights crying over Dimas,"

# Then the betrayal, delivered in the calm tone of customer service.
BETRAYAL = "so I sent him your unsent draft myself —"

# Finally, the signature nobody wants to receive from bedding.
RESIGNATION = "signed, your future ex-pillow."

ONE_LINER = " ".join((EVIDENCE, BETRAYAL, RESIGNATION))

DESTINATION = Path("/output/entry.txt")


def deliver() -> None:
    """Place the sentence where the gate expects to find it."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes((ONE_LINER + "\n").encode("utf-8"))


def main() -> None:
    deliver()
    print(TITLE)
    print(ONE_LINER)


if __name__ == "__main__":
    main()
