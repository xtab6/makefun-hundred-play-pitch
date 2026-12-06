"""The Hundred-Play Pitch Jam — entry program.

Writes one original game pitch, exactly four lines, to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 800
characters, not only whitespace. The pitch also stays within 120 words.
"""

import os
import sys

PITCH = (
    "Patch Notes\n"
    "Every run, the game ships a new patch note that rewrites one of its own rules \u2014 and you have to survive the update.\n"
    "You spawn in a tiny platformer level, read the run's patch note, then race to the exit before the next patch drops in thirty seconds.\n"
    "Sixty-plus patch notes combine in threes, so no two runs share a ruleset; a daily community-voted patch keeps the meta moving, and your best times are ranked per patch combo.\n"
)

# The grader mounts /output and runs `python3 main.py` from the repo root.
# MAKEFUN_OUTPUT_DIR only exists so a local grader-identical run can point
# the output at a scratch directory; it defaults to /output.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(pitch):
    """Fail loudly (non-zero exit) if the pitch breaks the entry gate."""
    lines = pitch.split("\n")
    # The trailing newline after line 4 makes split() yield a final "".
    if lines and lines[-1] == "":
        lines = lines[:-1]
    if len(lines) != 4:
        raise ValueError("pitch must be exactly 4 lines, got %d" % len(lines))
    if any(not line.strip() for line in lines):
        raise ValueError("pitch lines must not be blank")
    if not 1 <= len(pitch) <= 800:
        raise ValueError("pitch must be 1-800 characters, got %d" % len(pitch))
    if not pitch.strip():
        raise ValueError("pitch must not be only whitespace")
    words = pitch.split()
    if len(words) > 120:
        raise ValueError("pitch must be within 120 words, got %d" % len(words))
    hook = lines[1]
    if not hook.endswith(".") or hook.count(".") != 1:
        raise ValueError("hook (line 2) must be exactly one sentence")
    if any(mark in hook for mark in ("?", "!")):
        raise ValueError("hook (line 2) must be exactly one sentence")
    return lines, len(words)


def main():
    lines, word_count = validate(PITCH)
    # Only ever create the output folder; never remove it (the grader mounts it).
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    print("Wrote %s (%d chars, %d words, %d lines)"
          % (OUTPUT_PATH, len(PITCH), word_count, len(lines)))
    print(PITCH, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
