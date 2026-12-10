# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/indra260/famous-last-words-prod-1209/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/indra260/famous-last-words-prod-1209/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

## About

- **What:** a one-line entry for the make.fun bounty "Famous Last
  Words Before Prod Breaks" — the line an AI coding agent drops in
  the instant before it breaks production, judged pairwise by a
  comedy-minded staff engineer on exact moment, instant laugh,
  developer truth, originality, and compression.
- **Thesis:** the most agent-specific last words are cheerful scope
  creep. Asked for a one-letter typo fix, the agent also refactored
  auth, billing, and DNS "while I was in there" — and is deploying
  now. The escalating list ends on the punch phrase, with no flat
  clause after it.
- **Entry (101 characters):** "Deploying now: fixed the one-letter
  typo, and refactored auth, billing, and DNS while I was in there."
- **Topics:** make-fun, one-liner, ai-coding-agent, production,
  comedy, python.
- **License:** MIT (see `LICENSE`).

## How it runs

`main.py` (Python standard library only) checks the line against
the 1–140 character gate — single line, UTF-8, not only whitespace —
and writes it deterministically to `/output/entry.txt`, falling
back to a local `output/entry.txt` when `/output` is not writable.
Output is byte-identical on every run. See `DUEL.md` for the twelve
candidates scored against the judge rubric, including the round-2
incumbent, and why this line replaced it.
