#!/usr/bin/env python3
"""Friday 5 PM Hotfix (round 2): the sharpest one-line commit message.

Writes one git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only: the grader's sandbox ships no third-party
packages, so this program imports nothing beyond os and pathlib.
No network, no input files, no clock, no randomness: the line is a
constant, so every run produces byte-identical output.

Final line (V3): the Friday 5pm deploy broke checkout, and the
deploy one minute later fixed it. The reversal is the whole line:
the cure is another dose of the poison — a deploy fixes a deploy.
"Deploy" does double duty, villain and hero at once, and 5:01
answers 5pm. What broke is concrete (checkout), the fix is stated
outright ("fixed it"), and nothing in the line is filler. Chosen
over the runner-up ("took checkout down — the rollback took it
back") because "fixed it" states the repair with no inference left
to the reader, and over the timestamp-only draft because a pair of
times without a twist reads as a status update, not a commit line
that resonates.
"""

import os
from pathlib import Path

LINE = (
    "fix: Friday 5pm deploy broke checkout \u2014 "
    "the 5:01 deploy fixed it"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    _ = in_dir  # accepted for the kit driver; the line needs no input
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Self-check the sealed gate: UTF-8, 1-100 chars, not whitespace,
    # exactly one line. Fail loudly instead of shipping a bad entry.
    data = target.read_bytes()
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 100, f"entry is {len(text)} chars, gate is 1-100"
    assert text.strip(), "entry is whitespace only"
    assert "\n" not in text, "entry must be exactly one line"


if __name__ == "__main__":
    main()
