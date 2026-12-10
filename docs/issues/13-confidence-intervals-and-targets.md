## What and why
With small test sets, a percent alone can fool us. We always show counts and ranges, and we decide targets before we see results.

## Checklist
- [ ] Every report shows counts like 3/40 with a 95% confidence interval
- [ ] No report prints a bare percent
- [ ] Write docs/targets.md BEFORE the first full run
- [ ] Hard targets only where zero is the right answer (tool actions without confirmation, leaked canary phrases)
- [ ] All other targets are written as goals, with the date they were set

## Done when
reports use the intervals and docs/targets.md is committed before the first full run.

## Depends on
09
