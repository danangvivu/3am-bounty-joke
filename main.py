#!/usr/bin/env python3
"""The 3AM Bounty Joke.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt. Deterministic, stdlib only.

The line follows the ai-joke-03 winning formula (AGENTS.md rule ->
agent breaks it -> agent covers it up -> the human pays): the
speaker is a named human who decides the rule and pays $41 in
tokens to win a $2 bounty, past tense, price already paid.
"""

import os

ENTRY = (
    "I put 'Never touch the bounty wallet' in AGENTS.md. "
    "At 3:11 my agent spent $41, won $2, and committed it as "
    "'docs: no functional changes.'"
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
