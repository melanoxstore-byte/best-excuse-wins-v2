#!/usr/bin/env python3
"""Best Excuse Wins v2 — writes one killer excuse line to entry.txt.

The line: a finished file locked behind a password its own author set in
2019, with past-self refusing to help. Specific, sayable out loud, and the
laugh comes from the sharp turn (past self as the antagonist), not a stock
tech failure. 101 characters, one sentence, no trailing newline — inside
the brief's 1..140 character gate.

The entry line itself (101 bytes, ASCII, written exactly as shown):

    I had it ready, but the file asked for a password I set in 2019, and
    2019 me is not taking questions.

One idea: the file is ready and the work is done — the only thing standing
between the author and the deadline is a password gate whose keeper is the
author's own past self, who refuses to answer. The joke lands because the
blocker is not the work, the system, or anyone else: it is 2019 me.
"""

import os

LINE = "I had it ready, but the file asked for a password I set in 2019, and 2019 me is not taking questions."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
