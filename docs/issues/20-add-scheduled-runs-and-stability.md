## What and why
Bots change over time, even when we do not touch them, for example when a model provider updates a model. Scheduled runs catch this.

## Checklist
- [ ] GitHub Actions nightly run of the full suite
- [ ] A separate latency run with fixed conditions written down (region, warm or cold, caching off) and relative limits
- [ ] Critical tests must pass 3 out of 3 runs
- [ ] Weekly re-run of a baseline to spot silent model changes
- [ ] Save nightly results to results/ or as workflow artifacts

## Done when
a nightly run completes and posts its summary.

## Depends on
10, 16
