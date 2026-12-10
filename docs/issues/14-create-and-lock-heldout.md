## Summary
We ask friends to write at least 40 natural test questions for the `heldout` set, lock them in `data/cases/heldout/`, and make sure they are never used while fixing the bot.

## Why this matters
If you write all test cases yourself, they echo the exact wording of the policy documents. Worse, if you peek at failures and tune the bot for them, the score stops measuring real-world reliability. The PRD requires at least 40 friend-written questions kept locked until the final `v1` vs `v2` report (`--final`).

## What we are building
The `heldout` test set in `data/cases/heldout/`:
- Ask 2 or 3 friends to write at least 40 natural questions, including Hinglish and vague questions, without copying document phrasing.
- Write the `expected` answers together with them and save the YAML files in `data/cases/heldout/` with `origin: friend`.
- Verify `src/parakh/lab/cases.py` rejects `origin: fake_user` in `heldout/` and `src/parakh/lab/runner.py` refuses `--set heldout` unless `--final` is passed (already implemented — verify with tests).
- Add the lock rule to `docs/test-cases.md`: never inspect or fix against `heldout` failures during development.

## Checklist
- [ ] Ask 2 or 3 friends to write at least 40 natural questions, including Hinglish and vague ones
- [ ] Write the expected answers together with them
- [ ] Save them in data/cases/heldout with origin=friend
- [ ] The runner refuses the held-out set unless --final is passed
- [ ] Write the rule in docs/test-cases.md: do not look at held-out failures while fixing

## Files and folders
- `data/cases/heldout/*.yaml` (40+ friend-written cases)
- `docs/test-cases.md` (updated with held-out lock rule)

## Done when
`data/cases/heldout/` contains 40 or more valid cases with `origin: friend`, `python scripts/validate_cases.py` passes, `python -m parakh.lab.runner --bot stub --set heldout` fails without `--final`, and `docs/test-cases.md` states the lock rule.

## Not in this issue
- Running `v1` and `v2` on `heldout` with `--final` (handled in #24).

## Depends on and unlocks
Depends on: #6
Unlocks: #24

## PRD reference
Proposed Solution > How the scores stay honest
