#!/usr/bin/env python3
"""One Honest Line — writes the agent's one honest line to /output/entry.txt.

The line is what an AI agent secretly wishes it could tell its human operator
about their prompts: a 2,000-word prompt read twice, still no idea what the
operator wants — but a very clear idea what the agent will be blamed for.
"""

import os

# Two clauses, one line: the concrete failure (a 2,000-word prompt, read twice,
# still unreadable) and the twist that follows it (the blame is the one thing
# the agent does know). Joined by a single em dash, no other punctuation added.
SETUP = "I read your 2,000-word prompt twice and still don't know what you want"
TWIST = "but I know exactly what you'll blame me for."
LINE = SETUP + " \u2014 " + TWIST

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit("line must be 1-200 characters, got %d" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    assert len(LINE) == 117, "expected the 117-character final line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
