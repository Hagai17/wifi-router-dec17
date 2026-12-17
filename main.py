#!/usr/bin/env python3
"""Our Only Ten Seconds -- the first thing the router ever said.

The confession, beat by beat:

- "I die during the finale every night" owns the crime as charged.
  This is not a dropout or a firmware bug; the death is timed to the
  worst moment and it repeats nightly, which is exactly the mystery
  the owner has been swearing at.
- "because the router next door reboots at 11:58" supplies a motive
  nobody would guess, made believable by the clock time. Standing
  arrangements have schedules; so does this one. "Reboots" is also
  the only verb a router would ever use for keeping an appointment.
- "and I won't miss our only ten seconds alone" is the punchline:
  every ruined finale was a rendezvous in the reboot window. The
  defiance of "won't miss" keeps it deadpan rather than apologetic,
  and the sentence ends on "alone", so the romance is the last
  thing ringing.

Nothing is explained beyond that, because the joke is that the box
blinking in the corner has had somewhere to be all along.
"""

import os
import sys

# The entry itself: one sentence, kept as a single literal so what is
# read here is byte-for-byte what the judge receives.
LINE = "I die during the finale every night because the router next door reboots at 11:58, and I won't miss our only ten seconds alone."

# Competition gate: UTF-8 text, 1 to 280 characters, not only white
# space, and (per the brief) a single line.
MIN_CHARS = 1
MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    """Check the line against the gate; return its character count."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, count)
        )
    line.encode("utf-8")  # the gate reads the file as UTF-8
    return count


def output_path():
    """Where to write: $ENTRY_OUTPUT when set, else the gate's path."""
    return os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT


def main():
    try:
        count = validate(LINE)
    except ValueError as error:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1

    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print("(%d characters, written to %s)" % (count, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
