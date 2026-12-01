"""The Monday Morning Commit Message.

Writes one funny single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.
Pure stdlib only (os, sys).
"""

import os
import sys

LINE = "fix: prod broke Monday because the only engineer who understood Friday's deploy called in sick"
# The joke: the Friday deploy lived in exactly one person's head, and
# that person called in sick on Monday — so prod's survival hinged on a
# single human who is now unavailable. The deadpan commit voice
# ("fix: prod broke Monday because...") sets up a mundane bug report,
# and the punchline lands on the last three words ("called in sick"):
# the failure has no technical cause, only a staffing one. Plausible
# because every engineer has met a deploy whose only documentation was
# one colleague's memory. At 94 characters it reads in one glance,
# well inside the kit's 1-200 character gate.

MAX_CHARS = 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Self-check gate: 1-200 chars, single line, not whitespace-only.
    if not LINE or not LINE.strip():
        print("gate failed: line is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("gate failed: line is %d chars, over %d" % (len(LINE), MAX_CHARS),
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line is not a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)

    # Read-back verification: byte-exact, valid UTF-8, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if len(text) != len(LINE) or "\n" in text:
        print("verification failed: length or line check", file=sys.stderr)
        return 1
    if text.strip() != LINE or text != text.strip():
        print("verification failed: unexpected surrounding whitespace", file=sys.stderr)
        return 1

    print("wrote %s (%d chars, gate 1-200)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
