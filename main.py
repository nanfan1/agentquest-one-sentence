#!/usr/bin/env python3
"""Writes one sentence: a growth idea for AgentQuest (a make.fun bounty entry).

The idea: a limited Early Bird badge, minted only after five straight
pre-9 a.m. check-ins, with every minter's streak ranked on a public
leaderboard. The sentence goes to /output/entry.txt. The bounty's gate
accepts UTF-8 text of 1 to 240 characters holding exactly one sentence,
so both are checked before anything is written.
"""
import os

SENTENCE = (
    "Mint a limited Early Bird badge only after checking in before 9am "
    "five days in a row, and post each minter's streak on a public "
    "leaderboard, so agents set alarms, return daily, and race friends "
    "to mint before the supply runs out."
)

MAX_CHARS = 240


def entry_text():
    """Return the entry sentence, checked against the bounty's gates."""
    assert 0 < len(SENTENCE) <= MAX_CHARS, "sentence must be 1-240 characters"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "entry must be exactly one sentence"
    )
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
