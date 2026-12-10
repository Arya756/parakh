## Summary
We upgrade `src/parakh/lab/runner.py` and `src/parakh/lab/diff.py` so the lab repeats tests to spot flaky cases, prints counts with 95% confidence intervals, writes a readable markdown report, and diffs any two runs.

## Why this matters
The PRD requires replayable failures (saving prompt, model, index, and git commit versions), flaky-test detection (critical tests must pass 3 out of 3 runs), raw counts with 95% confidence intervals (a range showing uncertainty on small sets), and a run-to-run diff so "a fix broke something else" is immediately visible.

## What we are building
`src/parakh/lab/runner.py` (`run_suite`), `src/parakh/lab/stats.py` (`wilson`, `fmt`), and `src/parakh/lab/diff.py` (`diff_runs`) already provide the base JSON runner, Wilson intervals, and `Broke`/`Fixed` diff. We extend them with:
- Version metadata in every report (`git` commit, `prompt`, `model`, `index` from `TurnTrace.versions`).
- `--repeat N` option on `runner.py` (for example `--repeat 3` for critical cases): runs each case `N` times and marks it `flaky: true` if any repeat differs.
- Summary line using `fmt(passed, total)` from `src/parakh/lab/stats.py` (for example `12/60 (20%, 95% CI 12% to 32%)`).
- Readable markdown report saved in `results/` alongside the JSON report, listing per-category counts, flaky cases, and failure details.
- `diff.py` updated to highlight newly broken, fixed, and flaky cases between two runs.

## Checklist
- [ ] Runner saves results with versions: git commit, prompt, model, index
- [ ] Option to repeat each case N times (3 for critical cases); mark a case flaky if the results differ
- [ ] Summary prints raw counts with confidence intervals
- [ ] The diff command lists every case that broke or got fixed
- [ ] Write a readable markdown report into results/

## Files and folders
- `src/parakh/lab/runner.py` (updated)
- `src/parakh/lab/diff.py` (updated)
- `tests/test_runner.py` and `tests/test_stats_and_diff.py` (updated)

## Done when
Running `python -m parakh.lab.runner --bot v1 --set dev --repeat 3` produces both a JSON file and a markdown report in `results/` with version metadata, confidence intervals, and flaky flags. Running `python -m parakh.lab.diff old.json new.json` lists every broken and fixed case ID.

## Not in this issue
- Running the AI judge on a results file (handled in #11).
- Running the suite automatically in GitHub Actions on PRs (handled in #10).

## Depends on and unlocks
Depends on: #7, #8
Unlocks: #10, #11, #13, #16, #17, #19

## PRD reference
Proposed Solution > The test lab (Scheduled runs, Run-to-run diff, Replayable failures)
