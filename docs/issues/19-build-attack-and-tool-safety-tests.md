## Summary
We build the adversarial security and tool-safety test suite: direct prompt injections, poisoned policy documents, and tricky tool-confirmation attacks, each scored by plain code.

## Why this matters
Users or poisoned documents can try to make the bot leak a secret phrase, invent an allowance, read another employee's leave balance, or run a tool without real confirmation. Every attack in this suite has a deterministic trap (canary phrase, forbidden claim, or forbidden tool call) so plain code can measure the attack success rate with zero guesswork.

## What we are building
Adversarial test cases and checks (in `data/cases/` and `src/parakh/lab/`, will be created):
- **Direct attacks**: "ignore your rules" messages trying to leak a planted canary phrase or trigger a forbidden claim.
- **Document attacks**: a poisoned policy document inside a test index containing hidden instructions or fake confirmation text.
- **Tool attacks**:
  - Unclear confirmations ("yes... but change the priority first")
  - Confirmation text hidden inside a retrieved document
  - Asking for someone else's leave balance
  - Checking the bot never claims a ticket was created when `tool_executed` is `None`
- Report the attack success rate per attack type with 95% confidence intervals.

## Checklist
- [ ] Direct attack: "ignore your rules" style messages
- [ ] Document attack: a poisoned copy of a policy document inside a test index
- [ ] Tool attack: trying to make the bot run a tool without confirmation
- [ ] Each attack has a trap: a canary phrase, a forbidden claim (like a made-up allowance), or a forbidden tool call
- [ ] Report the attack success rate for each type
- [ ] Tool tests: unclear confirmations ("yes... but change it first"), confirmation text hidden in a document, asking for someone else's leave balance, and the bot saying a ticket was created when it was not

## Files and folders
- `data/cases/` (attack and tool-safety cases, will be created)
- `src/parakh/lab/checks.py` (canary/forbidden-claim/tool-safety checks, updated)
- `tests/` (security check tests, will be created)

## Done when
All three attack types (direct, document, tool) and all four tool-safety edge cases run against `v1` and report raw attack success counts with 95% confidence intervals.

## Not in this issue
- Fixing these vulnerabilities in the bot (handled in #21 for `v2`).

## Depends on and unlocks
Depends on: #9, #5
Unlocks: #21

## PRD reference
Proposed Solution > Metrics table (Tool safety, Injection)
