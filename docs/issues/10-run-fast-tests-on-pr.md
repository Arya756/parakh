## Summary
We update `.github/workflows/fast-tier.yml` so every pull request runs unit tests plus a small, cheap smoke set of cases and fails if any smoke case flips from pass to fail.

## Why this matters
The PRD calls for a fast tier that runs on every change so regressions are caught before code is merged into `main`, while keeping CI cheap by using cached or minimal model calls on a small smoke set.

## What we are building
Update `.github/workflows/fast-tier.yml` and `README.md`:
- Run `pytest -q` (all unit tests) on every pull request and push to `main`.
- Run a small smoke subset of `dev` cases (using cheap or cached/recorded model calls with a strict cost/token cap) and compare against a committed baseline using `src/parakh/lab/diff.py`.
- Fail the CI job (non-zero exit code) if any smoke case flips from pass to fail.
- Add a GitHub Actions status badge for `Fast Tier` to the top of `README.md`.

## Checklist
- [ ] CI runs the unit tests and a small smoke set of cases
- [ ] The smoke set uses cheap or cached model calls and has a cost limit
- [ ] CI fails if a smoke case flips from pass to fail
- [ ] Add a status badge to the README

## Files and folders
- `.github/workflows/fast-tier.yml` (updated)
- `README.md` (updated with status badge)

## Done when
Opening a pull request runs `pytest -q` and the smoke set automatically. A test pull request that breaks a smoke case causes `Fast Tier` to fail in GitHub Actions, and `README.md` displays the live status badge.

## Not in this issue
- Nightly full-suite runs and scheduled latency benchmarks (handled in #20).

## Depends on and unlocks
Depends on: #9
Unlocks: #20

## PRD reference
Proposed Solution > The test lab (Fast tier, on every change)
