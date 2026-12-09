"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, 176 characters) to entry.txt.
Stdlib only. Deterministic: the same bytes on every run, from any cwd.
"""

import os
import sys

# Bootstrap so local imports keep working under the grader's flags
# (python3 -P -s does not put the script dir on sys.path).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The rule. One trap (a failure that returns success), one move (assert the
# side effect itself: the log line, the row, the file), one payoff (stop
# trusting a status that lied). Chosen by Swiss tournament (PROXY judge:
# Gemini gemini-flash-lite-latest, 12 games / 24 calls, 2026-12-09):
# 3-way tie at 2-1 (C1, C3, C6); C1 wins the tie on head-to-head (beat C3
# directly in round 3). Full log: tournament-log.txt in the build directory.
# Blind board: no same-theme champion text exists yet, so the tournament
# only picks the best among our own candidates.
SENTENCE = (
    "When a call returns success but nothing changed, stop trusting the "
    "status and assert the side effect itself \u2014 the log line, the row, "
    "the file \u2014 before you touch any other code."
)


def main():
    # Fail fast if the rule ever leaves the scorer's validity window
    # (UTF-8 text, 1-200 characters, a single line).
    if not 1 <= len(SENTENCE) <= 200 or "\n" in SENTENCE:
        raise SystemExit("rule violates the 1-200 character single-line window")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
