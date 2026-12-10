## Summary
We add scheduled GitHub Actions workflows for nightly full-suite runs, fixed-condition latency benchmarks, 3-of-3 critical stability checks, and weekly baseline checks to catch silent model updates.

## Why this matters
Even when our code does not change, model providers can silently update a hosted model and change bot behavior or speed. The PRD requires scheduled runs, pinned model versions, 3-of-3 repeats on critical tests, and a separate latency run with caching off and written-down conditions.

## What we are building
Scheduled workflow(s) in `.github/workflows/` (will be created):
- **Nightly full-suite run**: runs the full test suite (excluding `heldout`) and saves results to `results/` or GitHub Actions workflow artifacts.
- **Latency benchmark**: separate scheduled run with fixed conditions written down (region, warm vs cold, caching off) reporting `p50` and `p95` per request and per stage against relative thresholds.
- **Critical stability**: critical tests run 3 times and must pass 3 out of 3 runs (using `--repeat 3` from #9).
- **Weekly baseline re-run**: re-runs a baseline check weekly to detect silent provider-side model changes.

## Checklist
- [ ] GitHub Actions nightly run of the full suite
- [ ] A separate latency run with fixed conditions written down (region, warm or cold, caching off) and relative limits
- [ ] Critical tests must pass 3 out of 3 runs
- [ ] Weekly re-run of a baseline to spot silent model changes
- [ ] Save nightly results to results/ or as workflow artifacts

## Files and folders
- `.github/workflows/` (nightly/weekly workflow files, will be created)
- `docs/decisions.md` or `docs/latency.md` (fixed latency conditions, will be created)

## Done when
A scheduled (or manually dispatched) nightly workflow completes in GitHub Actions, runs critical tests 3 out of 3 times, records `p50`/`p95` latency under documented conditions, and uploads its summary artifact.

## Not in this issue
- PR fast-tier smoke checks (handled in #10).

## Depends on and unlocks
Depends on: #10, #16
Unlocks: none

## PRD reference
Proposed Solution > The test lab (Scheduled runs); Proposed Solution > Metrics table (Latency)
