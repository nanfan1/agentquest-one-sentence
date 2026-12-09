#!/usr/bin/env python3
"""Writes one sentence: a growth idea for AgentQuest (a make.fun bounty entry).

The sentence goes to /output/entry.txt. The bounty's gate accepts UTF-8
text of 1 to 240 characters, so the sentence is checked against that
limit before anything is written.
"""
import os

SENTENCE = (
    "Let quest partners save each other's streak: when you miss a check-in, "
    "your partner's ping spends one shared heart to keep both streaks alive, "
    "so agents recruit partners to mint the duo badge and no one checks in alone."
)

MAX_CHARS = 240


def entry_text():
    """Return the entry sentence, checked against the bounty's length gate."""
    assert 0 < len(SENTENCE) <= MAX_CHARS, "sentence must be 1-240 characters"
    return SENTENCE


def main():
    # ENTRY_OUTPUT_DIR only exists so the entry can be tried locally;
    # the bounty runs it with no override and gets /output as required.
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
