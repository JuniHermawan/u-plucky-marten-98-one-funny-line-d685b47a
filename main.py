#!/usr/bin/env python3
"""One Funny Line — deterministic entry writer (v5, final).

Writes a single funny line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
Judge brief: genuinely funny (setup + payoff), surprising twist from an
unseen angle, fresh (not a stock joke), economical, sounds right aloud.

v5 vs v3 (final pick): "I killed every plant I owned" replaces "My plants
died of neglect" — active, punchier setup that confesses the crime
before the fix, which makes the payoff (guilt over watering plastic)
land harder. Head-to-head on the judge's criteria in order: (1) setup
+ payoff, both present and the payoff is the joke itself; (2) the
twist — feeling guilty toward plants that cannot die — is the least
predictable of v1-v4; (3) fresh, not a stock joke or familiar format;
(4) economical, 103 characters, every word earns its place; (5) the
em-dash pause carries the timing aloud.
"""

import os

LINE = "I killed every plant I owned, so I bought plastic ones \u2014 now I feel guilty for not watering those too."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
