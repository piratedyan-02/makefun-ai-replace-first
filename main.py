#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One Line: What Will AI Replace First by 2027?"
($5, winner takes all, $0.25 entry fee, https://make.fun/bounty/u-nenkmaulana98-ops-one-line-what-will-ai-replace-ddb16abd),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. Names exactly one thing AI will replace first by the end of 2027, with the concrete mechanism: marketing teams generating fifty copy variants before lunch, leaving the human only to pick the least embarrassing one. Specific beats clever-vague: a named task, a number, a scene.
"""

import os
from pathlib import Path

LINE = (
    "First to go: the junior copywriter's first draft \u2014 by 2027 every marketing team will generate fifty variants before lunch and only hire a human to pick the least embarrassing one."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
