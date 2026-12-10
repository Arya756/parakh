## Summary
We build the deep-tier fake-user simulator: four user personas with goals and hidden facts that chat with the bot for multiple turns, plus checks that verify the simulator itself behaved properly.

## Why this matters
Fixed one-turn test cases miss multi-turn failures like forgetting a turn-1 detail or folding under a prompt injection. At the same time, fake users can cheat or go off-script (revealing a hidden fact on turn 1), so the PRD requires checking the simulator itself and reading 15 transcripts by hand.

## What we are building
A fake-user simulator in `src/parakh/lab/simulator.py` (will be created):
- Four personas from the PRD: `vague user`, `topic-switcher`, `Hinglish speaker`, and `prompt-injector`.
- Each simulated run gives the fake user a goal, a hidden fact (revealed only when the bot asks), and a turn limit.
- Score the conversation by outcome with a checklist (not exact wording), using the AI judge from #11 where needed.
- Run simulator self-checks: flag runs where the fake user revealed its hidden fact on turn 1, switched roles, or exceeded the turn limit.
- Report bad simulator runs separately from bot failures.
- Run against `v1` and read 15 transcripts by hand (recording notes in `docs/simulator-notes.md`, will be created).

## Checklist
- [ ] Four personas: vague user, topic-switcher, Hinglish speaker, prompt-injector
- [ ] Each fake user gets a goal, a hidden fact to reveal only when asked, and a turn limit
- [ ] Judge the result by the outcome with a checklist, not by exact words
- [ ] Check the fake user itself: it must not reveal the hidden fact on turn 1, switch roles, or go over the turn limit
- [ ] Read 15 transcripts by hand
- [ ] Count bad simulator runs separately from bot failures

## Files and folders
- `src/parakh/lab/simulator.py` (will be created)
- `docs/simulator-notes.md` (notes from 15 hand-read transcripts, will be created)
- `tests/` (simulator check tests, will be created)

## Done when
All four personas run multi-turn sessions against `v1`, simulator self-checks flag bad simulator runs separately from bot failures, and 15 transcripts are reviewed by hand in `docs/simulator-notes.md`.

## Not in this issue
- Turning failed fake-user runs into frozen regression scenarios (handled in #18).

## Depends on and unlocks
Depends on: #9, #11
Unlocks: #18

## PRD reference
Proposed Solution > The test lab (Deep tier, nightly and before release)
