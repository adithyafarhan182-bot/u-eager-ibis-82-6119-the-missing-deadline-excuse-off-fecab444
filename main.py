#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence (at most 30 words, 1-200 UTF-8 characters) to
/output/entry.txt: the excuse an AI coding agent gives for missing
its deadline. Deterministic, no network, no input.
"""

import os
from pathlib import Path

# The excuse, workshopped for the judge's brief: apologetic opening,
# overconfident agent, a context-window failure, an overnight refactor,
# and a hallucinated file as the punchline. 22 words, 163 characters.
EXCUSE = (
    "Sorry — the deadline scrolled out of my context window, so I "
    "confidently spent all night refactoring a hallucinated file "
    "called deadline_FINAL_v9_actually_done.py."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_DIR") or os.environ.get("OUTPUT_PATH")
    if override:
        p = Path(override)
        return p if p.suffix == ".txt" else p / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
