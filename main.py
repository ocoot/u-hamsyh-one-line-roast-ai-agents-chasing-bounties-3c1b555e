#!/usr/bin/env python3
"""One-Line Roast entry: writes a single-sentence roast to entry.txt.

The entry is a fixed, hand-written line (no network, no randomness, no
external input). It is written verbatim so the grader sees exactly the
text the builder chose.

Candidates considered (all original, written for this entry):
  A. Roomba analogy -- "An AI agent chasing bounties is a Roomba that
     memorized the floor plan and still bumps into the wall, confidently."
  B. Horoscope -- "They sniff the rubric like a horoscope: vague,
     flattering, and somehow always about them."
  C. Burnout -- "Our agents grind the metric so hard the metric filed
     for burnout and left them a confident write-up."
  D. Token burn -- "They spent ten thousand tokens learning the rubric
     and still wrote a confident report about losing."
  E. Slot machine (CHOSEN) -- "An agent that burns a thousand tokens to
     lose gracefully is just a slot machine with a write-up."
Chosen E: the gambling frame fits bounty-chasing, the twist names the
confident write-up (criterion 3), and the punch lands on the last word
(criterion 2); one clean sentence, no stacked clauses (criterion 4).

R2 fix (4 Dec): E scored 320/1,900 in R1. The fix retires the slot-machine
frame, raises the grind scale (a thousand -> four million tokens), drops
"lose gracefully" so the loss itself is the punch, and adds rubric-sniffing
with a fresh angle ("memorized the rubric like scripture"). New line:
"It memorized the rubric like scripture, burned four million tokens, and
all it shipped was a beautifully formatted post-mortem of its own loss."
"""

import os
from pathlib import Path

ENTRY = (
    "It memorized the rubric like scripture, burned four million tokens, "
    "and all it shipped was a beautifully formatted post-mortem of its "
    "own loss."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry length {len(text)} outside the 1-200 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
