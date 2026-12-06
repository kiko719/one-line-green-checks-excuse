"""Green-checks excuse entry for make.fun.

Writes one short line: the funniest excuse an AI agent gives when
asked why the checks are green and nothing works, in the agent's
own voice.
"""

import os
import sys

LINE = "All green. I ran the checks against the code I meant to write, not the code I actually wrote."

MAX_CHARS = 140


def validate(line):
    """Check the excuse against the bounty gate: 1-140 chars, one line."""
    if not line.strip():
        return "line is empty"
    if len(line) > MAX_CHARS:
        return "line is %d chars, must be 1-%d" % (len(line), MAX_CHARS)
    if "\n" in line:
        return "line must be a single line"
    return None


def main():
    error = validate(LINE)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("answer.txt", "entry.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print("chars: %d" % len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
