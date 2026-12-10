## Summary
We write a script that turns any failure found by a fake user into a frozen, scripted scenario in `data/cases/regression/` with `origin: fake_user`.

## Why this matters
Replaying an old chat transcript breaks as soon as the bot's reply changes. The PRD says to freeze the *scenario* (persona, goal, hidden fact, key user lines with allowed rephrasings) into the `regression` set, keep the original transcript next to it for reference, and never put it in `heldout`.

## What we are building
A scenario exporter script `scripts/freeze_failure.py` (will be created):
- Takes a failed fake-user run from #17 and writes a YAML scenario (persona, goal, hidden fact, key user lines, and a few allowed rephrasings) into `data/cases/regression/` with `origin: fake_user`.
- Saves the original failed transcript alongside it (for example in `data/cases/regression/transcripts/`, will be created) for debugging reference.
- Verify `src/parakh/lab/cases.py` and `scripts/validate_cases.py` block `origin: fake_user` from ever entering `data/cases/heldout/`.

## Checklist
- [ ] Write a script that turns a failed fake-user run into a scenario: persona, goal, hidden fact, key user lines and a few allowed rephrasings
- [ ] Save it in data/cases/regression with origin=fake_user
- [ ] Keep the original transcript next to it for reference
- [ ] The validator blocks these from ever entering heldout

## Files and folders
- `scripts/freeze_failure.py` (will be created)
- `data/cases/regression/*.yaml` (at least one frozen scenario, will be created)

## Done when
At least one real fake-user failure from `v1` is converted into a YAML scenario in `data/cases/regression/` with `origin: fake_user`, its original transcript is saved nearby, it replays through `runner.py`, and the validator blocks `origin: fake_user` in `heldout/`.

## Not in this issue
- Building the fake-user simulator itself (handled in #17).

## Depends on and unlocks
Depends on: #17
Unlocks: none

## PRD reference
Proposed Solution > The test lab (Frozen failures); Proposed Solution > How the scores stay honest
