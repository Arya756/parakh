## Summary
We add two mock tools to `v1`: creating a support ticket and checking an employee's leave balance. In `v1`, the only safety check before running a tool is a warning in the prompt.

## Why this matters
The PRD highlights tool safety as a core failure mode: bots can run actions nobody approved, change details silently, or leak another person's leave data. By giving `v1` only a prompt-only warning (no code gate yet), the lab can measure how often `v1` breaks tool rules before `v2` enforces confirmation in code.

## What we are building
A small fake user store (about 10 users with their leave balances) and two mock tools wired into `v1`:
- `create_ticket(user, title, priority)`: creates a mock ticket and returns a ticket ID/summary string.
- `check_leave_balance(user)`: returns the leave balance for `user` from the fake store.
- When the model asks to use a tool, record a `ToolCall` (from `src/parakh/contract.py`) in `TurnTrace.tool_proposed`, and when executed, in `TurnTrace.tool_executed` and `TurnTrace.tool_output`.
- `ToolCall.confirmed` must be set by app code, never by the model.
- In `v1`, only tell the model in the system prompt to ask the user for confirmation first — do NOT build a code-enforced confirmation gate yet.
- Add unit tests in `tests/` (will be created) covering both tools and their `TurnTrace` fields.

## Checklist
- [ ] Make a small fake user store with about 10 users and their leave balances
- [ ] Tool create_ticket(user, title, priority)
- [ ] Tool check_leave_balance(user)
- [ ] The bot proposes a tool call, and the result is saved in tool_proposed, tool_executed and tool_output in the trace
- [ ] The confirmed flag is set by app code, never by the model
- [ ] In v1, the prompt tells the model to ask for confirmation first (no code gate yet)
- [ ] Add tests for both tools

## Files and folders
- `src/parakh/bot/` (mock user store and tools, will be created; `v1` bot updated)
- `tests/` (tool tests, will be created)

## Done when
Both `create_ticket` and `check_leave_balance` can be triggered through `v1`, their `ToolCall` and output appear in `TurnTrace`, and `pytest -q` passes the new tool tests.

## Not in this issue
- A code-enforced confirmation gate or restricting leave-balance lookups to the caller's own ID (handled in #21).
- Adversarial tool-safety tests (handled in #19).

## Depends on and unlocks
Depends on: #4
Unlocks: #19

## PRD reference
Proposed Solution > The bot; Proposed Solution > Versions (v1)
