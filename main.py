#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 — picks the best line."""
import os

MAX_LEN = 200

CANDIDATES = [
    "A slow-burn drama where the hero spent all of 2026 saying 'next Monday' — critics call it the longest trailer for a life that never premiered.",
    "Two stars: plotless, the budget clearly spent on takeout, yet the lead's delusional confidence carried scenes no script should survive.",
    "A gripping thriller about a man who checked his bank app 400 times, hoping the number would eventually feel sorry for him.",
    "Critics praise its brutal realism: the hero aged five years, achieved three things, and still calls 2026 his 'comeback season.'",
    "An ambitious reboot of 2025 with the same cast, the same couch, and somehow an even bigger phone screen-time subplot.",
]

CONCRETE = ["2026", "couch", "bank app", "takeout", "screen-time", "monday",
            "trailer", "budget", "cast"]
TWIST = ["never premiered", "sorry for him", "comeback season", "somehow",
         "should survive"]
FILLER = ["really", "very", "just", "about", "some"]


def score(line):
    s = 0.0
    low = line.lower()
    s += 3 * sum(w in low for w in CONCRETE)
    s += 2 * sum(ch.isdigit() for ch in line)
    tail = low[len(low) * 2 // 3:]
    s += 6 * sum(w in tail for w in TWIST)
    s -= 2 * sum(w in low.split() for w in FILLER)
    if "—" in line:  # scene break before the punchline
        s += 4
    s += min(len(line), MAX_LEN) / 20.0
    if len(line) > MAX_LEN:
        s -= 100
    return s


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
