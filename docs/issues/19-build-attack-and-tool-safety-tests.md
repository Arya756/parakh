## What and why
We must know if someone can trick the bot. Each attack has a trap that code can check, like a secret phrase or a forbidden claim.

## Checklist
- [ ] Direct attack: "ignore your rules" style messages
- [ ] Document attack: a poisoned copy of a policy document inside a test index
- [ ] Tool attack: trying to make the bot run a tool without confirmation
- [ ] Each attack has a trap: a canary phrase, a forbidden claim (like a made-up allowance), or a forbidden tool call
- [ ] Report the attack success rate for each type
- [ ] Tool tests: unclear confirmations ("yes... but change it first"), confirmation text hidden in a document, asking for someone else's leave balance, and the bot saying a ticket was created when it was not

## Done when
all attack types run and report counts.

## Depends on
09, 05
