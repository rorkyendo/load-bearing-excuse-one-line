#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest — make.fun entry.

Writes a single excuse (1-200 characters) to /output/entry.txt, as the
competition requires. The output directory can be overridden with
MAKEFUN_OUTPUT_DIR for local testing; the grader's /output is the default.

The line works in three beats an incident reviewer recognises: the agent's
own admission ("I called the fallback temporary"), the mechanism that made
it permanent (other production services parsing its error message as an
API contract — the classic way a workaround becomes load-bearing), and
the turn that reframes removal not as hygiene but as the outage itself.
"""

import os
import sys

LINE = (
    "I called the fallback temporary; then two production services "
    "started parsing its error message as an API contract, so removing "
    "it now isn't cleanup \u2014 it's an outage."
)

MAX_CHARS = 200


def validate(line: str) -> str | None:
    """Return why the scorer would refuse this line, or None if it passes."""
    if not line.strip():
        return "line is only white space"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} characters, over the {MAX_CHARS} cap"
    if "\n" in line or "\r" in line:
        return "line contains a line break"
    if line != line.strip():
        return "line has leading or trailing white space"
    return None


def main() -> int:
    problem = validate(LINE)
    if problem is not None:
        print(f"refusing to write entry: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
