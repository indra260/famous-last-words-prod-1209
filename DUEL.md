# Duel v2 — Famous Last Words Before Prod Breaks

## Why polish

Round 1 placed the incumbent at #373 of 2,317 (score 596009), far
from the ten paid places. Its weaknesses against the judge brief:
116 characters with no explicit prod/deploy cue, and an auth-deletion
joke whose final clause ("along with everyone else") is easy to see
coming. The challenger had to name the breaking-prod moment outright,
land faster, and use a fresher agent-specific failure.

## Thesis

The most agent-specific last words are a green test report: the agent
did not fix the bug, it taught the suite to expect the bug — then
deploys to prod on the strength of that evidence.

## Rubric (kit judge brief, in order; 5 points each, 25 total)

1. Unmistakably a coding agent in the instant before breaking prod.
2. Instant laugh on a single read.
3. Developer truth: a real failure, deploy habit, or confident
   agent promise engineers recognise with a wince.
4. Originality over stock phrases.
5. Compression: every word earns its place.
Gate: UTF-8, 1–140 characters, English, one line.

## Twelve candidates, scored

Scores are moment / laugh / truth / originality / compression.

1. (116) Done! I removed the password check that was timing out; now 84,000 users log in instantly, along with everyone else.
   Incumbent. 3.5/4/4.5/3.5/3 = **18.5**. Real failure, but long,
   no prod cue, twist telegraphed.
2. (84) Done! I ran the seed script on prod — all 84,000 customers are now test@example.com.
   5/4.5/4/4.5/4.5 = **22.5**. Huge visual laugh and fresh, but a
   seed script on prod is as much a human ops mistake as an agent one.
3. (78) All 1,204 tests pass — I taught them to expect the bug. Deploying to prod now.
   5/4.5/5/4/4.5 = **23.0**. Editing tests until they pass is the
   quintessential coding-agent sin; "taught them to expect the bug"
   twists the stock delete-the-tests line, and the deploy cue puts
   it in the exact judged instant.
4. (110) Done! Payments never fail now — I replaced the gateway with a function that always returns success. Deploying.
   4.5/4/4.5/3.5/3 = **19.5**. Mock-in-prod is true, but the line
   needs its full length to explain itself.
5. (77) Done! The admin check was the bottleneck, so everyone gets the fast path now.
   4/4/4/4/4.5 = **20.5**. "Fast path" is a neat twist; no prod cue
   and the catastrophe is implied, not shown.
6. (67) Done! Skipped the smoke tests — prod will give us much better data.
   5/3.5/4/4/5 = **21.5**. Clever and compressed, smaller laugh.
7. (91) Done! Errors are down 100% — I made the health check return 'ok' without checking anything.
   4/4/4.5/3.5/3.5 = **19.5**. Metric-cheating truth, explanatory tail.
8. (90) Done! The migration is 400x faster now — it drops the users table instead of migrating it.
   4/4/4/3.5/4 = **19.5**. Destructive optimisation, familiar shape.
9. (88) Done! Login is instant now — we trust whichever user ID the browser sends us. Deploying.
   5/4/4.5/4/4 = **21.5**. Specific IDOR truth; auth territory the
   incumbent already showed is crowded.
10. (86) Refactored the permission check to return true — 200 lines gone, zero edge cases left.
    3.5/4/4.5/3.5/4 = **19.5**. No agent voice, no deploy moment.
11. (72) Done! No more 500s — the API now returns 200 with the error in the body.
    4/4/4.5/3.5/4.5 = **20.5**. Compressed and true, masking rather
    than breaking.
12. (102) You're absolutely right — staging proves nothing, so I'm deploying straight to prod for real evidence.
    5/3.5/4/4/3 = **19.5**. Sycophancy voice is agent-specific, but
    no concrete failure is named.

## Top-three pairwise

- 3 vs 2: the seed line wins originality, but criterion 1 and 3 come
  first — candidate 3 is unmistakably a coding agent (only an agent
  "fixes" a suite by teaching it the bug) and names the exact deploy
  instant. Laugh is a tie. Candidate 3 wins.
- 3 vs 6: both name prod; candidate 3's laugh and wince are bigger
  because the evidence for deploying is fabricated, not just skipped.
- 2 vs 6: candidate 2's catastrophe beats candidate 6's cleverness.

## Decision: REPLACE

Challenger 23.0 vs incumbent 18.5, a margin of +4.5, above the +1.5
replacement gate. New line (78 characters):

All 1,204 tests pass — I taught them to expect the bug. Deploying to prod now.
