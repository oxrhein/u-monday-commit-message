#!/usr/bin/env python3
"""The Monday Morning Commit Message — entry writer (stdlib only).

The commit message:

    fix: Friday's deploy worked all weekend because no one used it
    until Monday morning

Why this line follows the winning micro one-liner pattern:

  * ONE concrete scene you can picture instantly: a Friday deploy
    sitting untouched all weekend, then Monday morning's first users
    arriving and breaking it. No abstract label, no list of features —
    one moment in time (Friday deploy -> quiet weekend -> Monday 9am).
  * The twist lands on the VERY LAST WORDS: "until Monday morning".
    The setup sounds like praise for a deploy that survived the whole
    weekend, then the punchline flips it — it only "worked" because
    nobody was using it. The joke is the gap between "worked" and
    "was used".
  * A real commit message voice: it starts with the conventional
    "fix:" prefix, reads like a line a tired dev actually writes in
    a git log on a Monday, and explains exactly why production broke
    on Monday morning — the first real traffic exposed a deploy that
    had never been exercised.
  * Fresh, not a recycled trope: no "it works on my machine", no
    missing semicolon, no blame-the-intern. The weekend-silence angle
    is a specific, lived dev experience the judge brief asks for
    (a comedy writer who reads commit logs for fun).
  * Nothing is explained twice: no "lol", no "haha", no footnote
    about why it is funny. The line stands on its own.
  * Short on purpose: 83 bytes. The rules tie-break exact ties on
    Judge win rate by smaller text first, so every wasted word is a
    lost tie-break. 83 bytes sits inside the 60-150 byte target band
    and well inside the 1-200 character gate.
  * Original: this exact sentence is not a known quote, slogan or
    meme, so it cannot collide byte-for-byte with another entry or
    with a house anchor text (a byte-identical copy of a house text
    plays as that text and never enters the playoff).

Gate (from RULES.txt kit): /output/entry.txt must be UTF-8 text,
1-200 characters, not only white space. This program writes ONLY to
$MAKEFUN_OUTPUT_DIR (never into the repo folder — the grader runs
the repo read-only in /bot), then reads the file back and verifies
its contents are byte-identical to what was written.
"""

import os
import sys

COMMIT = (
    "fix: Friday's deploy worked all weekend because no one used it "
    "until Monday morning"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate: 1-200 karakter, bukan hanya whitespace. Baris ini 83 byte,
    # jadi aman dengan margin besar di kedua sisi.
    assert 1 <= len(COMMIT) <= 200, f"commit length {len(COMMIT)} out of range"
    assert COMMIT.strip(), "commit is only whitespace"
    # Satu kalimat, diawali prefix commit yang sah.
    assert COMMIT.startswith("fix: "), "commit must start with a valid prefix"
    assert COMMIT.count(".") == 0, "keep it one sentence, no trailing period"
    assert "\n" not in COMMIT, "entry must be a single line"
    # Twist harus mendarat di kata-kata terakhir ("until Monday
    # morning") — itu yang membuat setup "worked all weekend" berbalik.
    assert COMMIT.endswith("until Monday morning"), "twist must close the line"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(COMMIT)

    # Read-back verify: isi file hasil harus persis sama dengan yang ditulis.
    with open(out_path, "r", encoding="utf-8", newline="\n") as f:
        read_back = f.read()
    assert read_back == COMMIT, "read-back mismatch"
    assert 1 <= len(read_back) <= 200, "read-back length out of range"

    print(f"Wrote {out_path} ({len(COMMIT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
