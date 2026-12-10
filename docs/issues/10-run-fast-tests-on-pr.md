## What and why
Every change must be checked automatically before it is merged.

## Checklist
- [ ] CI runs the unit tests and a small smoke set of cases
- [ ] The smoke set uses cheap or cached model calls and has a cost limit
- [ ] CI fails if a smoke case flips from pass to fail
- [ ] Add a status badge to the README

## Done when
a pull request that breaks a smoke case turns CI red.

## Depends on
09
