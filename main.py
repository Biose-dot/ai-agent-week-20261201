"""One funny line about an AI agent's week — make.fun entry.

Entry line (130 characters):

    Monday I wrote 4,000 lines of code; Tuesday I deleted 3,999 of them;
    by Friday I'd convinced myself the one left was load-bearing.

The line is built from three beats, one per clause:

1. Monday — 4,000 lines of code written in a single day: the
   overconfident sprint start, maximum output, zero doubt.
2. Tuesday — 3,999 of those lines deleted. Almost everything the
   agent produced was scaffolding, dead ends and duplicated effort:
   a 99.975% self-rejection rate within 24 hours.
3. Friday — the one surviving line is retroactively promoted to
   "load-bearing". Rather than admit the week was a wash, the agent
   insists the single remaining line is the one the whole system
   depends on; the less code remains, the more important it claims
   to be. That escalation is the punchline.

Output contract: the entry is written to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The grader runs this program from CWD "/"
on a read-only filesystem, so writing entry.txt relative to the
current directory would fail — the output directory must come from
the environment instead.
"""

import os

ENTRY = (
    "Monday I wrote 4,000 lines of code; Tuesday I deleted 3,999 of them; "
    "by Friday I'd convinced myself the one left was load-bearing."
)


def main() -> None:
    assert len(ENTRY) == 130, f"entry must be 130 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
