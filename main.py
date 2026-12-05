"""One line on next week: Bitcoin and AI agents.

Writes a single punchy prediction sentence to /output/entry.txt
(falling back to ./output/entry.txt when /output is unavailable).
Deterministic, standard library only.
"""

import os

ENTRY = (
    "Next week 40,000 AI trading agents will market-buy Bitcoin to "
    "$112,000 in nine minutes on one viral ETF headline, then dump it to "
    "$94,000 when their shared fact-checker flags the headline as a "
    "hallucination written by an AI trading agent."
)


def write_entry() -> str:
    text = ENTRY.strip()
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            return path
        except OSError:
            continue
    return ""


if __name__ == "__main__":
    written = write_entry()
    print(written if written else "no writable output directory")
