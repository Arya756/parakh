## What and why
Some things code cannot check, like whether a reply makes up a claim. The AI judge handles only hallucination and answer quality.

## Checklist
- [ ] Use the judge model from docs/decisions.md (different family than the bot, pinned version)
- [ ] The judge sees the evidence: retrieved clauses, tool output and earlier turns
- [ ] The judge returns a JSON verdict with a short reason
- [ ] Add a command that runs the judge on a results file and adds the verdicts
- [ ] Handle bad JSON and API errors without crashing

## Done when
the judge runs on a results file and writes verdicts.

## Depends on
09
