## What and why
The held-out set is the honest test. We never use it while fixing the bot.

## Checklist
- [ ] Ask 2 or 3 friends to write at least 40 natural questions, including Hinglish and vague ones
- [ ] Write the expected answers together with them
- [ ] Save them in data/cases/heldout with origin=friend
- [ ] The runner refuses the held-out set unless --final is passed
- [ ] Write the rule in docs/test-cases.md: do not look at held-out failures while fixing

## Done when
40 or more held-out cases are saved and the runner blocks it without --final.

## Depends on
06
