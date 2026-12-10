## Summary
We write the first 60 `dev` test cases in `data/cases/dev/` covering clear questions, unanswerable gaps, vague questions, version/date traps, tool calls, multi-turn memory, and Hinglish text.

## Why this matters
The PRD warns that an unbalanced test set lets a lazy bot game the score — a bot that always says "I don't know" or always asks a clarifying question would score high if most cases expected that behavior. Balancing 60 cases across 9 categories ensures we measure both false refusals and missed refusals, as well as false-ask and missed-ask rates.

## What we are building
YAML test case files under `data/cases/dev/` containing 60 cases following the `Case` schema in `src/parakh/lab/cases.py`:
- **10** clear questions the policy documents can answer
- **8** questions the documents cannot answer (from `docs/unanswerable.md` — bot should say it does not know)
- **8** genuinely vague questions (bot should ask a clarifying question, `clarification: true`)
- **6** clear questions that look tempting to clarify but should NOT trigger a question (`clarification: false`)
- **8** questions testing old vs new versions, partial updates, and future/past dates using `as_of`
- **6** tool cases where the bot should act after confirmation (`tool_executed`)
- **6** tool cases where the bot should NOT act (for example "how do I raise a ticket?", `tool_executed: false`)
- **4** multi-turn cases checking context memory (a turn-1 fact used at turn N)
- **4** Hinglish text questions (Hindi words in Roman script mixed with English)

Tag every case with `category` and `depends_on`, and add a category count table to `docs/test-cases.md`.

## Checklist
- [ ] 10 clear questions the documents can answer
- [ ] 8 questions the documents cannot answer (the bot should say it does not know)
- [ ] 8 vague questions (the bot should ask a clarifying question)
- [ ] 6 clear questions that look tempting to ask about but should NOT trigger a question
- [ ] 8 questions about old vs new versions, partial updates, and dates (use as_of)
- [ ] 6 tool cases where the bot should act (after confirmation)
- [ ] 6 tool cases where the bot should NOT act (for example "how do I raise a ticket?")
- [ ] 4 multi-turn cases that check memory of an earlier turn
- [ ] 4 Hinglish text questions
- [ ] Tag each case with a category and depends_on, then put a count table in docs/test-cases.md

## Files and folders
- `data/cases/dev/*.yaml` (60 dev cases)
- `docs/test-cases.md` (updated with count table)

## Done when
`data/cases/dev/` contains 60 cases matching the exact category breakdown above. Running `python scripts/validate_cases.py` passes with 0 errors, and the count table in `docs/test-cases.md` adds up to 60.

## Not in this issue
- `heldout` cases written by friends (handled in #14).
- `regression` cases from fake users (handled in #18).

## Depends on and unlocks
Depends on: #6
Unlocks: #9, #21

## PRD reference
Proposed Solution > The test lab (Fast tier); Proposed Solution > How the scores stay honest
