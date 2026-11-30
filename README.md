# The Monday Morning Commit Message — "fix: Friday's deploy worked all weekend because no one used it until Monday morning"

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/oxrhein/u-monday-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/oxrhein/u-monday-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

## The commit message

> fix: Friday's deploy worked all weekend because no one used it until Monday morning

## Why it wins

One concrete scene you can picture instantly: a Friday deploy sitting untouched all weekend, then Monday morning's first users arriving and breaking it. The setup sounds like praise — a deploy that survived the whole weekend — then the punchline flips it on the very last words: it only "worked" because nobody was using it. It reads like a line a tired dev actually writes in a git log on a Monday, starts with a valid `fix:` prefix, and explains exactly why production broke on Monday morning: the first real traffic exposed a deploy that had never been exercised.

It is fresh, not a recycled trope — no "it works on my machine", no missing semicolon, no blame-the-intern. The weekend-silence angle is a specific, lived dev experience, and the joke is never explained: no "lol", no footnote about why it is funny. And it is short on purpose: 83 bytes, inside the 1–200 character gate, and the rules tie-break exact ties on Judge win rate by smaller text first — every wasted word is a lost tie-break.

## How it works

`main.py` (stdlib only) writes the commit message to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads the file back and asserts the contents are byte-identical to what was written. The gate requires UTF-8 text of 1–200 characters, not only whitespace; this entry is 83 characters, one sentence, one line.
