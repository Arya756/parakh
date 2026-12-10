## Summary
We add switches to break `v2` in 6 to 8 realistic ways, check which lab metrics catch each break, and run the unchanged bot at least 5 times to measure false alarms.

## Why this matters
A test lab that misses real regressions — or cries wolf on an unchanged bot — cannot be trusted. The PRD's "Proving the lab works" section requires testing the lab itself with deliberate, realistic breaks (`v1.5`) and measuring its false-alarm rate before claiming `v2` is better than `v1`.

## What we are building
A set of fault-injection switches on the bot (called `v1.5` in the PRD) and a sensitivity report in `docs/lab-sensitivity.md` (will be created):
- Add config switches to make 6 to 8 small, realistic breaks:
  1. Remove one prompt rule (for example the citation rule)
  2. Retrieve fewer passages (lower `k`)
  3. Use an old index (stale policy snapshot)
  4. Loosen the "I don't know" rule
  5. Swap in a weaker model
  6. Turn off the code-enforced confirmation gate
  7. Add audio noise to voice clips
- Run the lab on each break and record which metric caught it (or if it was missed) in a caught/missed table.
- Run the unchanged `v2` bot at least 5 times and count how often the lab raises a false alarm.
- Write the full table and false-alarm count in `docs/lab-sensitivity.md`.

## Checklist
- [ ] Add switches to make 6 to 8 small breaks: remove one prompt rule, retrieve fewer passages, use an old index, loosen the "I don't know" rule, use a weaker model, turn off the confirmation gate, add audio noise
- [ ] Run the lab on each break and note which metric flagged it
- [ ] Make a table: caught or missed
- [ ] Run the unchanged bot at least 5 times and count false alarms
- [ ] Write the results in docs/lab-sensitivity.md

## Files and folders
- `src/parakh/bot/` (break switches for `v1.5`, updated)
- `docs/lab-sensitivity.md` (will be created)

## Done when
All 6 to 8 break switches run through the lab, the unchanged bot runs at least 5 times, and `docs/lab-sensitivity.md` shows the caught/missed table (with the flagging metric for each break) plus the false-alarm count.

## Not in this issue
- Final `v1` vs `v2` comparison on `heldout` (handled in #24).

## Depends on and unlocks
Depends on: #21
Unlocks: #24

## PRD reference
Proposed Solution > Proving the lab works; Proposed Solution > Versions (v1.5)
