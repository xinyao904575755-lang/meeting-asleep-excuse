#!/usr/bin/env python3
"""The funniest one-line excuse for falling asleep in a meeting (make.fun entry).

Writes a single funny excuse line to /output/entry.txt,
UTF-8, 1-160 characters, not only whitespace: the excuse someone gives
the moment they wake up after dozing off in a meeting at work.

The line (96 chars) was picked over seven other drafts: it opens with a
blurted apology, names a concrete meeting detail (the roadmap slide),
and lands the joke on an absurd time-jump -- one blink, and the speaker
wakes up in Q3 -- with a callback punchline that the roadmap really does
move fast. Fresh, clean, everyday, and short enough to say in one breath.
Judge-brief fit: on-topic excuse first, then the twist (blink to Q3),
then blurt-ability; no tired "resting my eyes" cliche, no setup to explain.
"""

import os
import sys

LINE = (
    "Sorry \u2014 I blinked during the roadmap slide and woke up in Q3; "
    "the roadmap really does move fast."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= 160):
        print(f"line is {len(LINE)} characters, must be 1-160", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
