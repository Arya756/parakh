## What and why
We need a balanced set, so a bot that always asks questions or always refuses cannot look good.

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

## Done when
60 cases pass the validate script and the count table matches.

## Depends on
06
