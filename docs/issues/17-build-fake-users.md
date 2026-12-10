## What and why
Fake users find problems that fixed tests miss. Each has a role, a goal and a hidden fact.

## Checklist
- [ ] Four personas: vague user, topic-switcher, Hinglish speaker, prompt-injector
- [ ] Each fake user gets a goal, a hidden fact to reveal only when asked, and a turn limit
- [ ] Judge the result by the outcome with a checklist, not by exact words
- [ ] Check the fake user itself: it must not reveal the hidden fact on turn 1, switch roles, or go over the turn limit
- [ ] Read 15 transcripts by hand
- [ ] Count bad simulator runs separately from bot failures

## Done when
fake users run against v1 and the simulator checks work.

## Depends on
09, 11
