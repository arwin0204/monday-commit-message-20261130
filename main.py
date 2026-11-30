"""Monday Morning Commit Message.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt (MAKEFUN_OUTPUT_DIR).

The line is fixed and hand-written: the humour lives in the reversal --
the Friday deploy did not break on Monday, it spent the whole weekend
quietly realising it never worked at all, and Monday morning is simply
when somebody finally noticed. That keeps it plausible (broken all
along, discovered Monday), quick (one glance), and fresh (no "it worked
on my machine", no reboot joke).

Deterministic by construction: no clock, no randomness, no network, no
input. Every run writes the exact same bytes.
"""

import os

# The entry: one sentence, 96 characters, plain ASCII.
MESSAGE = (
    "fix: production broke Monday because Friday's deploy "
    "spent the weekend realizing it never worked"
)

# Safety net only: if the line above ever failed the gate, fall back to
# the shortest honest version of the same joke.
FALLBACK = "fix: Friday's deploy never worked; Monday just noticed"


def valid(text):
    """Gate mirror: one line of UTF-8 text, 1-200 chars, not blank."""
    if not text or text.isspace() or not 1 <= len(text) <= 200:
        return False
    # One sentence, one line: no newline may sneak into the entry.
    return "\n" not in text and "\r" not in text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = MESSAGE if valid(MESSAGE) else FALLBACK
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
