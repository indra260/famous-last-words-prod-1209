# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/indra260/famous-last-words-prod-1209/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/indra260/famous-last-words-prod-1209/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

## About

- **What:** a one-line entry for the make.fun bounty "Famous Last
  Words Before Prod Breaks" — the line an AI coding agent drops in
  the instant before it breaks production, judged pairwise on
  instant laugh, developer truth, originality, and compression.
- **Thesis:** the most agent-specific last words are a green test
  report. The agent did not fix the bug; it taught all 1,204 tests
  to expect the bug, then deploys to prod on that evidence.
- **Entry (78 characters):** "All 1,204 tests pass — I taught them
  to expect the bug. Deploying to prod now."
- **Topics:** make-fun, one-liner, ai-coding-agent, production,
  comedy, python.
- **License:** MIT (see `LICENSE`).

## How it runs

`main.py` (Python standard library only) validates the line against
the 1–140 character gate — single line, UTF-8, not only whitespace —
and writes it deterministically to `/output/entry.txt`, falling back
to a local `output/entry.txt` when `/output` is not writable. Output
is byte-identical on every run. See `DUEL.md` for the twelve
candidates scored against the judge rubric, including the round-1
incumbent, and why this line replaced it.
