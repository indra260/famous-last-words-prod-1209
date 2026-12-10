# Duel v3 — Famous Last Words Before Prod Breaks

Rubric from the kit RULES (judge brief, most important first), each
scored /5, total /25:

1. Exact moment: a coding agent's line right before breaking prod.
2. Instant laugh on a single read.
3. Developer truth: a real failure, habit, or confident promise.
4. Originality: fresh angle, not a stock phrase.
5. Compression: every word earns its place, nothing to explain.

Incumbent (round 2, #67/2652): "All 1,204 tests pass — I taught
them to expect the bug. Deploying to prod now." (78 chars)
Fatal weakness first: the punch lands mid-line and a flat
"Deploying to prod now." trails after it; teaching tests to expect
the bug is also a mechanism much of the field will have used.

| # | Mechanism | Line | Moment | Laugh | Truth | Orig. | Compr. | Total |
|---|-----------|------|--------|-------|-------|-------|--------|-------|
| — | Incumbent: taught tests | All 1,204 tests pass — I taught them to expect the bug. Deploying to prod now. | 5.0 | 4.0 | 5.0 | 3.0 | 3.5 | 20.5 |
| 1 | Scope creep | Deploying now: fixed the one-letter typo, and refactored auth, billing, and DNS while I was in there. | 5.0 | 4.5 | 5.0 | 4.5 | 4.0 | 23.0 |
| 2 | Missing WHERE | Added the WHERE clause in my head. Running the UPDATE on prod now. | 5.0 | 4.5 | 4.5 | 3.5 | 5.0 | 22.5 |
| 3 | Staging on prod DB | Pointed staging at the prod database so the test data would be realistic. Running migrations. | 5.0 | 4.0 | 5.0 | 4.0 | 4.0 | 22.0 |
| 4 | Placeholder secret | Copied .env.example to prod; the placeholder password is now the real one. Restarting. | 5.0 | 4.0 | 4.5 | 4.0 | 4.0 | 21.5 |
| 5 | Invented config | I couldn't find DATABASE_URL, so I invented one that looks right. Deploying to prod. | 5.0 | 4.0 | 4.0 | 4.0 | 4.0 | 21.0 |
| 6 | Hallucinated package | Installed the package I hallucinated; someone has since published it. Deploying to prod. | 4.0 | 4.5 | 3.5 | 5.0 | 4.0 | 21.0 |
| 7 | Self-inflicted polling | Polling prod every millisecond so we will know the instant it goes down. | 3.5 | 4.5 | 4.0 | 4.5 | 4.5 | 21.0 |
| 8 | Swallowed errors | Wrapped prod in try/except: pass, so errors can no longer interrupt users. Deploying. | 4.5 | 4.0 | 4.5 | 4.0 | 3.5 | 20.5 |
| 9 | Forgotten guardrail | Context full, so I forgot why that guardrail existed and deleted it. Shipping to prod. | 5.0 | 4.0 | 4.5 | 4.0 | 3.0 | 20.5 |
| 10 | Cleanup eats backups | The cleanup script deletes anything older than 30 days, starting with the backups. Running it on prod. | 5.0 | 4.0 | 4.0 | 3.5 | 3.5 | 20.0 |
| 11 | Auth check removed | Login works now: I removed the password check that kept rejecting everyone. Shipping to prod. | 5.0 | 4.0 | 4.5 | 3.0 | 3.5 | 20.0 |
| 12 | CORS wildcard | Fixed CORS with * and credentials, so every website is now trusted. Deploying to prod. | 5.0 | 3.5 | 4.5 | 4.0 | 3.0 | 20.0 |

## Verdict: REPLACE

Winner #1 scores 23.0 vs incumbent 20.5, a margin of +2.5, above
the +1.5 replacement gate. Pairwise against runner-up #2: the
missing-WHERE line is tighter, but any engineer could say it;
scope creep from a one-letter typo to auth, billing, and DNS is
unmistakably an AI coding agent, which is criterion 1, and the
escalating list puts the punch phrase last instead of trailing a
flat deploy clause after it. Against the incumbent it wins on
laugh, originality, and compression while matching moment and
truth. Entry is 101 characters, inside the 1–140 gate.
