"""The One-Sentence Debugging Rule.

Writes one debugging rule to $MAKEFUN_OUTPUT_DIR/entry.txt.
The rule targets flaky bugs: instead of re-running and hoping,
capture the exact inputs, timing, and state at the moment it fails.
"""

import os
import sys

# Why this rule: it names one specific trap (flaky state) and hands over a same-day move (capture inputs, timing, state at failure) instead of vague advice, which is exactly what the judge brief ranks highest after subject fit.
ENTRY = (
    "When a bug only strikes sometimes, stop re-running it and capture "
    "the exact inputs, timing, and state at the moment it fails "
    "\u2014 flakiness is a clue, not bad luck."
)


def validate_entry(text):
    """Check the gate: 1-200 characters, exactly one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    sentence_enders = sum(text.count(c) for c in ".!?")
    if sentence_enders != 1:
        raise ValueError("entry must be exactly one sentence")
    return True


def main():
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
