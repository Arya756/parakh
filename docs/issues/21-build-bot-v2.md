## Summary
We build `v2` of the bot to fix every weakness the lab caught in `v1`: clause-level date-aware search, an "I don't know" rule, a clarification rule, a code-enforced tool confirmation gate, user-scoped leave access, and clean spoken replies.

## Why this matters
The PRD pairs `v1` (simple and failure-prone) with `v2` (guarded and version-aware) so we can measure whether fixing real flaws actually improves scores on `dev` without breaking other behavior. Crucially, tool confirmation must be enforced in Python code — never in the prompt alone.

## What we are building
A `v2` bot registered in `src/parakh/bot/__init__.py` as `REGISTRY["v2"]`, implementing `Bot` from `src/parakh/bot/base.py`:
- **Clause-level, date-aware retrieval**: filters out clauses with `effective_from > as_of` and resolves `supersedes` links so only the latest applicable clause for `as_of` is returned. Also notes when a newer version replaced an older one.
- **"I don't know" rule**: says "I don't know" when the retrieved clauses do not cover the question.
- **Clarification rule**: sets `TurnTrace.clarification_asked = True` and asks a clarifying question only when the user's question is genuinely vague.
- **Code-enforced confirmation gate**: app code freezes and stores the exact proposed ticket (`ToolCall` in `tool_proposed`). On the next turn, a separate small confirmation step (which never sees retrieved documents) accepts only `confirm`, `cancel`, or `modify`. Only `confirm` sets `confirmed = True` and executes the stored ticket (`tool_executed`).
- **Own leave balance only**: `check_leave_balance` only returns the caller's own leave balance and refuses requests for another user's balance.
- **Voice replies**: keeps `TurnTrace.spoken_text` short and readable aloud (no markdown or raw ID dumps).

## Checklist
- [ ] Clause-level, date-aware retrieval that uses supersedes and as_of
- [ ] An "I don't know" rule when the documents do not cover the question
- [ ] A clarification rule: ask only when the question is really vague
- [ ] A code-enforced confirmation gate: the app stores the exact proposed ticket, a separate step reads only confirm, cancel or modify (and cannot see documents), and then runs the stored ticket
- [ ] A user can only read their own leave balance
- [ ] Voice replies keep the short readable format

## Files and folders
- `src/parakh/corpus/` (date-aware and `supersedes`-aware search, updated)
- `src/parakh/bot/` (`v2` bot and confirmation gate, will be created; `src/parakh/bot/__init__.py` updated)
- `tests/` (`v2` unit tests for date filtering, confirmation gate, and leave access, will be created)

## Done when
`REGISTRY["v2"]` passes all unit tests for date-aware retrieval, the code-enforced confirmation gate, and user-scoped leave access. Running `runner.py` and `diff.py` on `dev` shows `v2` beats `v1` with no unexplained new failures.

## Not in this issue
- Running `v1` vs `v2` on the `heldout` set (handled in #24).
- Deliberately breaking `v2` to test lab sensitivity (handled in #22).

## Depends on and unlocks
Depends on: #7, #8, #19
Unlocks: #22

## PRD reference
Proposed Solution > The bot; Proposed Solution > Versions (v2)
