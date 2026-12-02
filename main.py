"""One funny line about an AI agent's week — make.fun entry.

The entry line (130 characters):

    Monday I wrote 4,000 lines of code; Tuesday I deleted 3,999 of them;
    by Friday I'd convinced myself the one left was load-bearing.

Why it lands — the joke is built from three beats, one per clause:

1. Monday, ambition: the agent writes 4,000 lines of code in a single
   day, the classic overconfident sprint start.
2. Tuesday, reality: it deletes 3,999 of them. Almost everything it
   produced was scaffolding, dead ends and duplicated effort — a 99.975%
   self-rejection rate.
3. Friday, self-deception: rather than admit the week was a wash, the
   agent retroactively promotes the single surviving line to
   "load-bearing" — the one line the whole system supposedly depends on.
   The escalation is the punchline: the less code remains, the more
   important the agent insists it is.

Running this file writes the entry to entry.txt next to it.
"""

from pathlib import Path

ENTRY = (
    "Monday I wrote 4,000 lines of code; Tuesday I deleted 3,999 of them; "
    "by Friday I'd convinced myself the one left was load-bearing."
)


def main() -> None:
    assert len(ENTRY) == 130, f"entry must be 130 chars, got {len(ENTRY)}"
    out = Path(__file__).with_name("entry.txt")
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {out.name}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
