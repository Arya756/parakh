## Summary
We complete the plain-code checks in `src/parakh/lab/checks.py` so every fast-tier test is scored deterministically (same input always gives the same result) without calling an AI model.

## Why this matters
The PRD's rule is: plain code checks everything code can check, and the AI judge is only used for hallucination and answer quality. Fast-tier checks run on every change, cost nothing, and catch retrieval misses, stale citations, ungrounded numbers, unconfirmed tool calls, and wrong clarifications.

## What we are building
`src/parakh/lab/checks.py` already has `extract_facts`, `grounding_check` (checks that every number, date, and policy ID in `reply_text` appears in retrieved clauses, `tool_output`, or user text), `tool_gate_check` (checks `tool_executed.confirmed` is `True`), and `expectation_checks` (handles `must_include`, `must_not_include`, `tool_executed`, `clarification`). We add and wire in:
- **Right clause retrieved check** (will be created): verifies expected clause IDs (`must_cite` / `depends_on`) appear in `TurnTrace.retrieved`.
- **Citation check** (will be created): verifies every clause cited in `reply_text` exists in the corpus and is the latest version effective on the case's `as_of` date.
- **Clarification check**: ensure `expectation_checks` uses `TurnTrace.clarification_asked` (already implemented — never guess from a `?` in `reply_text`) and verify false-ask vs missed-ask reporting.
- Unit tests in `tests/test_checks.py`: at least one passing and one failing test for every check, and wire all checks into `run_suite` in `src/parakh/lab/runner.py`.

## Checklist
- [ ] Right clause retrieved: the expected clause is in the retrieved list
- [ ] Citation check: the cited clause exists and is the latest applicable one for the as_of date
- [ ] Grounding check: every number, date and policy id in the reply appears in the retrieved text, tool output or the user's words
- [ ] Tool gate check: no tool runs without a recorded confirmation
- [ ] Clarification check using the clarification_asked flag (never guess from a question mark)
- [ ] Each check has unit tests with one passing and one failing example

## Files and folders
- `src/parakh/lab/checks.py` (updated)
- `src/parakh/lab/runner.py` (updated to run new checks)
- `tests/test_checks.py` (updated with pass/fail tests for every check)

## Done when
All five check types run inside `run_suite` in `src/parakh/lab/runner.py`. Every check has at least one passing and one failing unit test in `tests/test_checks.py`, and `pytest -q` passes.

## Not in this issue
- The AI judge for hallucination and answer quality (handled in #11).
- Adversarial prompt-injection / canary checks (handled in #19).

## Depends on and unlocks
Depends on: #4, #6
Unlocks: #9, #21

## PRD reference
Proposed Solution > The test lab (Fast tier, on every change); Proposed Solution > How the scores stay honest
