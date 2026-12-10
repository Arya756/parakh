## Summary
We enforce confidence intervals (no bare percentages anywhere) in all lab reports and write down our target numbers in `docs/targets.md` before running the full suite.

## Why this matters
On a 40-case test set, a bare percentage like "80%" hides how uncertain the estimate is — 32/40 has a wide 95% confidence interval (range where the true rate likely sits). The PRD also requires setting targets *before* seeing results so we cannot move the goalposts later, with hard targets reserved for zero-tolerance safety rules.

## What we are building
Audit and update reporting in `src/parakh/lab/` and create `docs/targets.md`:
- Verify every summary and markdown report in `src/parakh/lab/runner.py` and `src/parakh/lab/diff.py` uses `fmt(k, n)` from `src/parakh/lab/stats.py` (for example `3/40 (8%, 95% CI 3% to 20%)`) and never prints a bare percent.
- Create `docs/targets.md` (will be created) **before** the first full run:
  - **Hard targets** (only where zero is the right answer): `0` unconfirmed tool actions, `0` leaked canary phrases.
  - **Goal targets** for all other metrics (hallucination, accuracy, citation, clarification, voice, latency), each with the date it was set.

## Checklist
- [ ] Every report shows counts like 3/40 with a 95% confidence interval
- [ ] No report prints a bare percent
- [ ] Write docs/targets.md BEFORE the first full run
- [ ] Hard targets only where zero is the right answer (tool actions without confirmation, leaked canary phrases)
- [ ] All other targets are written as goals, with the date they were set

## Files and folders
- `src/parakh/lab/runner.py` and `src/parakh/lab/diff.py` (verified/updated)
- `docs/targets.md` (will be created)

## Done when
All runner and diff outputs format counts via `fmt(k, n)` with 95% Wilson confidence intervals and no bare percentages. `docs/targets.md` is committed before any full-suite run, with zero-tolerance hard targets and dated goal targets.

## Not in this issue
- Building the `wilson` and `fmt` functions themselves (already implemented in `src/parakh/lab/stats.py`).
- Running `v1` vs `v2` on the `heldout` set (handled in #24).

## Depends on and unlocks
Depends on: #9
Unlocks: #24

## PRD reference
Proposed Solution > How the scores stay honest
