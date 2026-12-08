"""Houseplant's one-line review of its caretaker.

The entry is picked the same way it was written: a shortlist of
candidate lines is scored 1-5 on specificity, surprise and freshness,
and only the highest scorer is written out. The plant is the judge
here, so the line keeps the plant's voice: a concrete routine up
front, then the reversal that the human is the one on trial.

Winning line (123 chars, 1 line, UTF-8, no trailing newline):
"He waters me on the 1st, sings to me daily, and shoved me behind
his ring light so his followers see a plant, not a corpse."
"""

import json
import os
import sys

# Candidates, each scored 1-5 on specificity / surprise / freshness.
CANDIDATES = [
    {
        "text": (
            "Day 312: he watered me with leftover coffee again, then told "
            "his date I am \"low maintenance.\" I am dying. He is thriving. "
            "Unfair."
        ),
        "scores": {"specificity": 4, "surprise": 3, "freshness": 3},
    },
    {
        "text": (
            "He waters me every third Sunday, calls it a routine, and I "
            "have learned to photosynthesize spite."
        ),
        "scores": {"specificity": 4, "surprise": 4, "freshness": 4},
    },
    {
        "text": (
            "Two stars. He talks to me daily, waters me monthly, and moved "
            "me away from the window for his ring light."
        ),
        "scores": {"specificity": 5, "surprise": 4, "freshness": 4},
    },
    {
        "text": (
            "He bought me for the aesthetic, forgot me for the winter, and "
            "now googles \"why is my plant sad\" in front of me."
        ),
        "scores": {"specificity": 4, "surprise": 3, "freshness": 3},
    },
    {
        "text": (
            "I asked for water. He gave me a pebble tray, a misting "
            "schedule, and a name. I am still thirsty."
        ),
        "scores": {"specificity": 3, "surprise": 4, "freshness": 4},
    },
    {
        "text": (
            "Performance review: he waters on schedule, forgets the "
            "schedule, then blames the sun. I give him one leaf. It is brown."
        ),
        "scores": {"specificity": 3, "surprise": 3, "freshness": 3},
    },
    {
        "text": (
            "He named me Fern, put me in a dark corner, and tells guests I "
            "am thriving. I have three leaves left and a lawyer."
        ),
        "scores": {"specificity": 4, "surprise": 5, "freshness": 4},
    },
    {
        # Winner of the maximize cycle: the two tied leaders were
        # reworked (ring-light prop reversal, "retained counsel"), then
        # the ring-light line won a second pass when "talks to me daily"
        # became "sings to me daily" - a sharper, more specific
        # caretaking cliche, and the plant's voice stays intact.
        "text": (
            "He waters me on the 1st, sings to me daily, and shoved me "
            "behind his ring light so his followers see a plant, not a "
            "corpse."
        ),
        "scores": {"specificity": 5, "surprise": 5, "freshness": 5},
    },
]


def total_score(candidate):
    return sum(candidate["scores"].values())


def pick_winner(candidates):
    ranked = sorted(candidates, key=total_score, reverse=True)
    best = ranked[0]
    if len(ranked) > 1 and total_score(ranked[1]) == total_score(best):
        raise SystemExit("tie at the top, refine the candidates first")
    return best


def validate(line):
    if not line or not line.strip():
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"entry is {len(line)} chars, gate is 1-199")
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    winner = pick_winner(CANDIDATES)
    line = validate(winner["text"])
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(json.dumps({
        "winner_score": total_score(winner),
        "chars": len(line),
        "bytes": len(line.encode("utf-8")),
        "path": out_path,
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
