## Summary
We unlock the `heldout` set once using `--final`, run `v1` and `v2`, and publish the honest comparison in `docs/results.md` with confidence intervals, per-case diffs, and failure severity tags.

## Why this matters
This is the payoff of the whole lab: an uncontaminated comparison of `v1` vs `v2` on friend-written questions we never tuned against. Reporting raw counts with 95% confidence intervals, what got worse, and what the lab could not test keeps the claims honest.

## What we are building
The final evaluation run and `docs/results.md` (will be created):
- Run `python -m parakh.lab.runner --bot v1 --set heldout --final` and `--bot v2 --set heldout --final` (plus the AI judge and voice suite).
- Compute raw counts with 95% confidence intervals (`fmt(k, n)`) for every category in the PRD metrics table.
- Generate the case-by-case `v1` to `v2` diff using `src/parakh/lab/diff.py`.
- Tag every failure with a severity (`wrong policy given` vs `awkward wording`) and stage (`speech`, `retrieval`, `generation`, or `tool`).
- Write `docs/results.md` with real numbers, any regressions, and what the lab could not test.

## Checklist
- [ ] Run v1 and v2 on the held-out set with --final
- [ ] Show counts with confidence intervals for each category
- [ ] Show the case-by-case diff from v1 to v2
- [ ] Add a severity tag to each failure (wrong policy given vs awkward wording)
- [ ] Write docs/results.md, including anything that got worse and what the lab could not test

## Files and folders
- `results/` (`v1` and `v2` held-out JSON/markdown reports)
- `docs/results.md` (will be created)

## Done when
Both `v1` and `v2` have completed `--final` held-out runs, and `docs/results.md` reports category counts with 95% confidence intervals, the `v1` -> `v2` diff, failure severity tags, regressions, and known lab limits.

## Not in this issue
- Changing `v2` to fix held-out failures (forbidden by the held-out rule).

## Depends on and unlocks
Depends on: #13, #14, #22, #23
Unlocks: #25

## PRD reference
Proposed Solution > The test lab (Replayable failures); Proposed Solution > How the scores stay honest; Proposed Solution > Versions (v2)
