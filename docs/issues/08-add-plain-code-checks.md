## What and why
The fast tests use plain code, with no AI judge, so they are cheap, quick and always give the same answer.

## Checklist
- [ ] Right clause retrieved: the expected clause is in the retrieved list
- [ ] Citation check: the cited clause exists and is the latest applicable one for the as_of date
- [ ] Grounding check: every number, date and policy id in the reply appears in the retrieved text, tool output or the user's words
- [ ] Tool gate check: no tool runs without a recorded confirmation
- [ ] Clarification check using the clarification_asked flag (never guess from a question mark)
- [ ] Each check has unit tests with one passing and one failing example

## Done when
all checks have tests and run in the runner.

## Depends on
04, 06
