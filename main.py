#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line (make.fun).

Candidate thinking
------------------
Field check first (45 submissions read via the competition API): the
crowded angles are save-money-but-bought-a-planner (twice, near-identical),
no-phone-after-10 / scrolling self-help videos (several screen-time
variants), no-sugar-then-cake, pizza place texting "we miss you",
dating-app auto-renew at 12:01, snoozing past a 5 a.m. alarm, leg day /
gym, burrito delivery, and fridge-light snacking. Anything in those lanes
starts the pairwise judging already looking like a copy, so all of them
were ruled out, along with the brief's warned-off generic gym/diet and
plain "new year, new me" lines.

Candidates considered:
1. Meditation: "I resolved to meditate daily; on Jan 1 I sat perfectly
   still for ten minutes and finally won an argument from 2019."
   Original and the year lands as a killer last word, but the laugh takes
   a beat to assemble (stillness vs. mental argument) and it is arguable
   whether he even broke the resolution -- he did sit down.
2. Houseplants: "I resolved to stop talking to my houseplants like
   coworkers, then at 12:04 promoted the fern for outperforming Dave."
   Most original of the three and "Dave" is a great unexplained last word,
   but relatability is thinner: fewer readers talk to their fern.
3. Patience in traffic (winner): "I resolved to be more patient, so at
   12:01 I honked once, politely, at a car that hadn't moved since last
   year."

Why the winner wins: it is unambiguously on-subject (resolution stated,
broken one minute into the year, exactly how), the laugh is instant --
everyone has honked at a car that would not move -- and "politely" gives
the narrator a doomed self-image in one word: he thinks the honk counts
as growth. The last two words do the turn: "since last year" reframes a
one-minute wait as a year-long one, which is precisely how impatience
feels, and it ends on the punch instead of explaining it. No field entry
uses patience/traffic, so it reads fresh next to the planner and phone
lines, and at 111 characters it is punchy without crowding the limit.
"""

from pathlib import Path

ENTRY = (
    "I resolved to be more patient, so at 12:01 I honked once, politely, "
    "at a car that hadn't moved since last year."
)


def validate(entry: str) -> str:
    """Enforce the brief: one line, 1-160 characters, valid UTF-8 text."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    line = entry.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters; limit is 160")
    # Round-trip through UTF-8 so any unencodable character fails loudly
    # here instead of producing a broken entry file.
    line.encode("utf-8").decode("utf-8")
    return line


def main() -> None:
    line = validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
