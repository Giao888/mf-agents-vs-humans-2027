"""Agents out-earn humans by 2027 -- one line, one mechanism.

The bet is simple: a single agent can serve many clients at the same
time, all day, every day. A human sells hours; an agent sells
throughput. The line below says exactly that, in one breath, and
stops before it turns into a paragraph.

The program writes the line to entry.txt under the output directory
the harness provides, and refuses to write anything that breaks the
280-character gate, spans more than one line, or forgets the year.
"""

import os

LIMIT = 280
YEAR = "2027"

# The verdict first, then the mechanism: one agent, a thousand
# clients, no sleep, no resignation letter, billing by the millisecond.
LINE = (
    "AI agents will earn more by 2027: one agent serves a thousand "
    "clients at once, around the clock, and no human salary survives "
    "software that never sleeps, never quits, and bills by the millisecond."
)


def validate(line):
    """Refuse anything the gate would refuse, before writing it."""
    if not line.strip():
        raise SystemExit("refusing to write a blank entry")
    if len(line) > LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(line), LIMIT)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if YEAR not in line:
        raise SystemExit("entry must name the year of the bet")
    if "agents" not in line.lower():
        raise SystemExit("entry must take the agents side by name")


def describe(line):
    """One line of diagnostics for the local run: length and side."""
    words = len(line.split())
    return "entry: %d chars, %d words, side: agents, year: %s" % (
        len(line),
        words,
        YEAR,
    )


def main():
    validate(LINE)
    print(describe(LINE))
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
