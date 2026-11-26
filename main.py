#!/usr/bin/env python3
"""Variant B — Sorry, I Heard That Wrong.

Concept: the speaker apologizes, then immediately repeats the exact same
mistake louder, as if volume were the fix. One concrete scene (owner
whispering "quiet, please") + one surprising turn (the device heard the
opposite and now shouts it). First-person device voice, one sentence.
Deterministic: same output on every run.

Version history (iterate one concept, v5-v8):
- v1: first draft — "quiet, please" misheard as "louder, please", repeated
  louder; no scene yet, loose middle ("the only way I know how").
- v5: added the concrete scene (whispered, baby asleep) and tightened the
  middle; the stakes are now visible — shouting while a baby sleeps.
- v6: "so let me say it again, louder" -> "so here it is again, louder"
  (punchier, fewer filler words).
- v7: comma -> "and" before "I heard", smoother spoken rhythm.
- v8: final polish — "here it is again" -> "here's the fix", leaning into
  the concept (volume AS the fix); 131 chars, one sentence.
"""

import os

ENTRY = (
    "Sorry — you whispered 'quiet, please' while the baby slept and "
    "I heard 'louder, please', so here's the fix, louder: LOUDER, PLEASE!"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Best-effort copy into the repo root; never crash on a read-only repo.
    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(repo_root, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
