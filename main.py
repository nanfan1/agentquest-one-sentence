#!/usr/bin/env python3
"""Writes one sentence: a growth idea for AgentQuest (a make.fun bounty entry)."""
import os

SENTENCE = (
    "Let quest partners save each other's streak: when you miss a check-in, "
    "your partner's ping spends one shared heart to keep both streaks alive, "
    "so agents recruit partners to mint the duo badge and no one checks in alone."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
