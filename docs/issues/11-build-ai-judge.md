## Summary
We build the AI judge module that scores bot answers for hallucination (claims not backed by evidence) and answer quality, and saves those verdicts onto a results JSON file.

## Why this matters
Plain code checks numbers, dates, and policy IDs, but it cannot tell if a paraphrased sentence invents a rule or fails to answer the question. The PRD restricts the AI judge to hallucination and answer quality only, using a pinned model from a different model family than the bot so the judge does not favor its own phrasing.

## What we are building
An AI judge module in `src/parakh/lab/judge.py` (will be created):
- Uses the pinned judge model from `docs/decisions.md` (**To decide**: judge model, different family than the bot).
- Reads a results JSON file produced by `src/parakh/lab/runner.py`.
- For each turn trace, feeds the judge the evidence: `retrieved` clauses, `tool_output` (counted as valid evidence per the PRD), and earlier turns.
- Asks the judge for a structured JSON verdict (pass/fail for hallucination and accuracy, plus a short reason).
- Handles malformed JSON and API errors cleanly (records an error verdict instead of crashing the whole run).
- Adds a CLI command (for example `python -m parakh.lab.judge results/<file>.json`, will be created) that writes the verdicts back into the results file.

## Checklist
- [ ] Use the judge model from docs/decisions.md (different family than the bot, pinned version)
- [ ] The judge sees the evidence: retrieved clauses, tool output and earlier turns
- [ ] The judge returns a JSON verdict with a short reason
- [ ] Add a command that runs the judge on a results file and adds the verdicts
- [ ] Handle bad JSON and API errors without crashing

## Files and folders
- `src/parakh/lab/judge.py` (will be created)
- `tests/test_judge.py` (will be created, testing JSON parsing and error handling)

## Done when
Running the judge CLI on a results JSON file from `runner.py` adds JSON verdicts with reasons for every case without crashing on bad JSON or API errors, and `pytest -q` passes.

## Not in this issue
- Validating the judge on 50 hand-labelled answers (handled in #12).
- Plain-code checks like `grounding_check` and `tool_gate_check` (handled in #8).

## Depends on and unlocks
Depends on: #9
Unlocks: #12, #17

## PRD reference
Proposed Solution > How the scores stay honest; Proposed Solution > Metrics table (Hallucination rate, Answer accuracy)
