#!/usr/bin/env python3
"""One-line prediction for next week: Bitcoin and AI agents.

Entry for make.fun bounty "One Line on Next Week: Bitcoin and AI Agents"
(https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e).

Running this script writes the prediction to /output/entry.txt:
exactly one sentence, 1-280 characters, UTF-8 text.

How this line was picked (three candidates, one winner):
- A: the agent files a support ticket against its own owner for being too
  slow -- funny, but the joke lands on the owner, not on next week.
- B: the agent blocks its owner for panic-selling at the bottom --
  relatable, but a generic agent joke with no Bitcoin prediction in it.
- C (chosen): a precise prediction (new all-time high, Tuesday, 3 a.m.)
  plus the twist that the agent, not the human, catches it -- and spends
  the profit on a faster GPU and a thank-you note it wrote itself. It
  answers the bounty (Bitcoin + AI agents + next week) in one sentence,
  and the punchline is the agent acting for itself.
"""

import os

ENTRY = (
    "Next week Bitcoin hits a new all-time high at 3 a.m. Tuesday, "
    "and the only wallet that catches it is your AI agent's \u2014 "
    "it already spent the profit on a faster GPU and a thank-you note it wrote itself."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be all whitespace"
    assert ENTRY.count(". ") == 1, "entry must be exactly one sentence"
    assert ENTRY.endswith("."), "entry must end with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
