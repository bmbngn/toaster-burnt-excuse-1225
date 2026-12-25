#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Toaster Gave entry.

Design notes (judge brief, in priority order):
1. On subject: first-person toaster, owner's breakfast burnt black --
   the sourdough, the reheating and the charcoal result are explicit,
   in English, one line, no title and no wrapping quotation marks.
2. Concrete specific detail: not a generic mishap but one owner's
   exact morning habit -- toast reheated through three showers, two
   snoozes and a "just a sec" that never meant a second.
3. Convincing toaster voice: petty and put-upon, a particular
   appliance with a particular grudge about being treated as a
   holding pen for breakfast nobody comes back for.
4. Punchline in the back half: the line builds a small ledger of
   grievances first, then lands on charcoal as a resignation letter
   -- the burn reclassified as the toaster quitting its job.
5. No generic filler: no accident, no apology, no shrug. The excuse
   is that the fourth pop-up was deliberate, and the ledger above it
   is the evidence.

The numbers are coherent on purpose: three showers, two snoozes and
one "just a sec" are the delays, and the fourth pop-up is the final
reheat at which the toaster gave up -- a descending 3-2-1 count the
reader feels without doing arithmetic. The brief's own example
details (crumb tray, blamed setting) are deliberately avoided: a
crowded field will flood both, so the grudge here is the owner's
habit instead. At 140 characters the line sits inside the
160-character gate with the punchline clear of the opening.
"""

import os
from pathlib import Path

ENTRY = (
    "I reheated your sourdough through three showers, two snoozes "
    "and one 'just a sec'; by the fourth pop-up, charcoal was my "
    "resignation letter."
)

MAX_CHARS = 160

# Generic filler and the brief's example details, which the field
# will overuse. None of them may appear.
OBVIOUS = (
    "accident",
    "sorry",
    "crumb tray",
    "setting",
    "dial",
    "oops",
)


def validate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text, "exactly one line"
    assert not text.startswith(('"', "'")), "no wrapping quotes"
    assert 1 <= len(text) <= MAX_CHARS, f"gate is 1..{MAX_CHARS} chars"
    lowered = text.lower()
    for phrase in OBVIOUS:
        assert phrase not in lowered, f"obvious angle present: {phrase}"
    # Brief anchors: toaster speaking, owner's toast, burnt result.
    assert text.startswith("I ")
    assert "your sourdough" in lowered
    assert "charcoal" in lowered
    # Coherent count: descending delays, then the fourth pop-up.
    for word in ("three", "two", "one", "fourth"):
        assert word in lowered, f"missing count word: {word}"
    # Punchline must sit in the back half of the line.
    assert lowered.index("resignation") > len(text) // 2


def report(text: str) -> str:
    """One-line grievance ledger, printed so a local run is checkable.

    Restates the delay count the excuse rests on (three showers,
    two snoozes, one "just a sec", fourth pop-up) beside the gate
    arithmetic, so any future edit that breaks either the count or
    the 160-character limit is visible in the run output itself.
    The judge only ever sees entry.txt.
    """
    words = len(text.split())
    headroom = MAX_CHARS - len(text)
    punch_at = text.lower().index("resignation")
    return (
        f"chars={len(text)}/{MAX_CHARS} headroom={headroom} "
        f"words={words} delays=3+2+1 pop-up=4th "
        f"punchline_at={punch_at} generic=absent"
    )


def main() -> None:
    validate(ENTRY)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")
    print(report(ENTRY))


if __name__ == "__main__":
    main()
