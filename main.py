"""The 9-Minute Continuance - one-line snooze excuse, final round.

Variants drafted fresh in-session:
1. CHOSEN: "Third snooze, 6:47 a.m.: my brain filed a 9-minute
   continuance, and the judge (also me, in pajamas) granted it."
   Exact time, snooze count, fake-legal number, twist last.
2. Rejected: "6:47, third snooze: under Blanket Law section 9, a dream
   interrupted before its verdict must be retried - I was the
   defendant." Near the 120-char cap and the twist is softer.
3. Rejected: "At 6:47, snooze #3: REM sleep has a 9-minute half-life,
   and I refuse to waste the other half on consciousness."
   Clever, but the pseudo-science is a familiar angle.
"""
import os

ENTRY = (
    "Third snooze, 6:47 a.m.: my brain filed a 9-minute continuance, "
    "and the judge (also me, in pajamas) granted it."
)


def check_gate(line):
    # Brief gate: exactly one non-empty line, at most 120 characters.
    assert line and "\n" not in line, "entry must be one non-empty line"
    assert len(line) <= 120, f"entry is {len(line)} chars, over 120"


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
