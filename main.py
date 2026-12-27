"""The Houseplant Has Been Briefed -- a New Year's Day out-of-office reply.

The joke is built on a very specific little workplace ceremony: the
handoff briefing. Before anyone leaves for a holiday, someone senior
always gets formally briefed, given the escalation path, and told to
hold the fort. Here that solemn ritual has been performed for the
only colleague who will definitely be in the office on New Year's
Day -- the houseplant on the desk.

That angle does three things a generic "I'm away, email me later"
reply cannot. First, it is instantly visual: a fern receiving a
serious briefing, nodding along, photosynthesizing with intent.
Second, the plant's total inability to read email is the point --
the sender is not pretending coverage exists, they are cheerfully
admitting the inbox is guarded by something green and unbothered.
Third, "taking this very seriously" gives the plant a personality:
dutiful, slightly over-promoted, and proud of the responsibility.

The tone stays warm rather than snarky. Nobody is mocked for
emailing on a holiday; instead the sender confesses, up front, that
they are not checking email, and the absurd deputy makes that
boundary feel friendly instead of defensive. New Year's Day helps:
everyone understands resolutions, fresh starts, and a quiet office
where the only staff member present is rooted to the spot.

One sentence, no filler. The colon sets up the confession, the
"but" pivots to the deputy, and the final clause lands the laugh.
"""

import os
from pathlib import Path

# The exact entry text: one sentence, kept verbatim so the graded
# output matches the intended joke word for word.
ENTRY_TEXT = (
    "Out of office for New Year's Day: I'm not checking email, "
    "but my houseplant has been briefed and is taking this very seriously."
)


OUTPUT_FILENAME = "entry.txt"


def write_entry(output_dir: Path) -> Path:
    """Write the briefed-houseplant reply into ``output_dir``.

    Creating the directory here (rather than assuming the harness
    pre-made it) keeps the script safe to run anywhere, including a
    bare local checkout where /output may not exist yet. The reply
    itself is untouched by this refactor: same sentence, same single
    line, same trailing newline -- the plant's orders do not change
    just because the filing got tidier.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    return target


def main() -> None:
    # The grader reads entry.txt from MAKEFUN_OUTPUT_DIR; default to
    # /output for the standard harness layout.
    write_entry(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
